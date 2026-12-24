'use strict';
{
/* ===== kısa yollar ===== */
const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
const RM = matchMedia('(prefers-reduced-motion:reduce)').matches;
const kar = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } return a; };
const W = {}; ADALAR.forEach((a, i) => a.k.forEach(([e, t, o, c, ct, cy]) => W[e] = { e, t, o, c, ct, cy, ada: i }));
const TOPLAM = Object.keys(W).length;
/* resim ve sesler ada ada paketlenir: p/a1.json … {kelime: [resim, ses]}; haritanın ve düğmelerin resimleri i/ klasöründedir */
const RES = {}, HAM = {}, PK = {}, cumleli = i => !!(ADALAR[i] && ADALAR[i].k[0][3]), DOS = new Set([...ADALAR.map(a => a.ik), 'bag', 'now']), coz = b => Uint8Array.from(atob(b), c => c.charCodeAt(0));
const res = w => RES[w] || DOS.has(w) || !W[w] ? `<img src="${RES[w] || `i/${w}.webp`}" alt="">` : `<img data-w="${w}" alt="">`;
const et = w => `<small class="${W[w].t.length > 12 ? 'u' : ''}">${W[w].t}</small>`;
/* cümle sesleri: p/b21.json … {kelime: ses} */
function cpaket(i) { return PK['b' + i] || (PK['b' + i] = fetch(`p/b${ADALAR[i].p}.json`).then(r => { if (!r.ok) throw r.status; return r.json(); }).then(d => { for (const w in d) HAM['#' + w] = coz(d[w]).buffer; }).catch(e => { delete PK['b' + i]; throw e; })); }
function paket(i) {
  return PK[i] || (PK[i] = (i === 'c' ? Promise.all(['p/c.json', 'p/c2.json'].map(u => fetch(u).then(r => { if (!r.ok) throw r.status; return r.json(); }))).then(a => Object.assign(...a)) : fetch(`p/a${ADALAR[i].p}.json`).then(r => { if (!r.ok) throw r.status; return r.json(); })).then(d => {
    for (const w in d) { RES[w] = URL.createObjectURL(new Blob([coz(d[w][0])], { type: 'image/webp' })); if (d[w][1]) HAM[w] = coz(d[w][1]).buffer; }
    $$('img[data-w]').forEach(e => { const u = RES[e.dataset.w]; if (u) { e.src = u; e.removeAttribute('data-w'); } });
  }).catch(e => { delete PK[i]; throw e; }));
}
const bugun = () => { const d = new Date(); return Math.floor((d.getTime() - d.getTimezoneOffset() * 6e4) / 864e5); };

/* ===== kayıt ===== */
const KEY = 'bavi-kelime-oyunu-1';
const goc = x => { if (x.v === 2) return x; const lv = {}; for (const i in x.lv || {}) lv[+i >= 20 ? +i + 8 : i] = x.lv[i]; if (x.cur && x.cur.ada >= 20) x.cur.ada += 8; return { ...x, lv, v: 2 }; };      // eski kayıtta (62 ada) 20 ve sonrası 8 kayar
const BOS = { v: 2, gv: null, w: {}, lv: {}, cur: null, para: 0, sapka: '', gozluk: '', renk: '', mallar: [], rekor: 0, cik: [], final: 0, ses: true, gun: 0, seri: 0, sav: 0, hik: 0 };
let S = { ...BOS }, kayitVar = true;
try { const x = JSON.parse(localStorage.getItem(KEY) || 'null'); if (x) S = { ...BOS, ...goc(x) }; } catch (e) { kayitVar = false; }
const DURAK = i => [...(i ? ['k'] : []), 't0', 't1', 't2', 'o', 'e', 'h', 'd'];      // köprü, üç tanışma, oyun, perde, harf treni, düello
const durakCevir = () => { if (S.cur && typeof S.cur.st === 'number') S.cur.st = ['t0', 't1', 't2', 'h', 'd'][S.cur.st] || 't0'; }; durakCevir();
const kaydet = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { kayitVar = false; } };

/* ===== hatırlama takvimi: bildikçe aralık açılır, unutunca başa döner ===== */
const ARA = [0, 1, 2, 4, 8, 16, 35];
function hatirla(w, ok) { const k = S.w[w] || (S.w[w] = { s: 0, d: 0 }); k.s = ok ? Math.min(6, k.s + 1) : Math.max(1, k.s - 2); k.d = bugun() + (ok ? ARA[k.s] : 1); }
const bilinen = () => Object.keys(S.w).filter(w => W[w]);
const zamani = () => bilinen().filter(w => S.w[w].d <= bugun()).sort((a, b) => S.w[a].d - S.w[b].d || S.w[a].s - S.w[b].s);
const biten = () => { let n = 0; while (S.lv[n]) n++; return n; };
function gunIsle() { const b = bugun(); if (S.gun === b) return; S.seri = S.gun === b - 1 ? S.seri + 1 : 1; S.gun = b; }

/* ===== ses ===== */
let AC = null, calan = null; const BUF = {};
function ac() {
  if (!AC) { try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; AC = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return null; } }
  if (AC.state !== 'running') AC.resume().catch(() => {});
  return AC;
}
addEventListener('pointerdown', ac, true); addEventListener('keydown', ac, true);
async function sesAl(w) {
  if (BUF[w]) return BUF[w]; const a = ac(); if (!a) throw 0;
  await (w[0] === '#' ? cpaket(W[w.slice(1)].ada) : paket(W[w].ada)); const b = HAM[w].slice(0);
  return BUF[w] = await new Promise((t, x) => a.decodeAudioData(b, t, x));
}
async function soyle(w) {
  if (!S.ses) return;
  try { const b = await sesAl(w); if (calan) try { calan.stop(); } catch (e) {} const n = calan = AC.createBufferSource(), g = AC.createGain(); g.gain.value = 1.25; n.buffer = b; n.connect(g).connect(AC.destination); n.start();
    $$('.ses').forEach(x => { x.classList.add('cal'); setTimeout(() => x.classList.remove('cal'), b.duration * 1000); });
    await new Promise(t => setTimeout(t, b.duration * 1000)); } catch (e) {}
}
function ton(f, t = 0, d = .12, tip = 'triangle', v = .14, f2 = 0) {
  if (!S.ses || !AC || AC.state !== 'running') return; const z = AC.currentTime + t, o = AC.createOscillator(), g = AC.createGain();
  o.type = tip; o.frequency.setValueAtTime(f, z); if (f2) o.frequency.exponentialRampToValueAtTime(f2, z + d);
  g.gain.setValueAtTime(.0001, z); g.gain.exponentialRampToValueAtTime(v, z + .012); g.gain.exponentialRampToValueAtTime(.0001, z + d); o.connect(g).connect(AC.destination); o.start(z); o.stop(z + d + .02);
}
const NOTA = [523, 587, 659, 784, 880, 1047, 1175, 1319];
const fxs = {
  dogru: k => { const n = NOTA[Math.min(k, 7)]; ton(n, 0, .11); ton(n * 1.5, .08, .2); },
  yanlis: () => { ton(230, 0, .16, 'sawtooth', .06, 150); ton(170, .13, .22, 'sawtooth', .05, 110); },
  pat: () => ton(900, 0, .09, 'square', .09, 160), ham: () => [0, .11, .22].forEach(t => ton(210, t, .07, 'square', .06, 120)),
  cevir: () => ton(420, 0, .06, 'sine', .1, 640), harf: i => ton(440 + i * 60, 0, .08, 'triangle', .13),
  duduk: () => { ton(660, 0, .22, 'triangle', .1); ton(830, 0, .22, 'triangle', .08); ton(660, .28, .4, 'triangle', .1); ton(830, .28, .4, 'triangle', .08); },
  vur: () => { ton(1300, 0, .12, 'square', .05, 300); ton(140, .1, .2, 'sine', .22, 60); },
  bayram: () => [523, 659, 784, 1047, 784, 1047, 1319].forEach((f, i) => ton(f, i * .11, .22, 'triangle', .14)),
  gul: () => [300, 260, 300, 260, 220].forEach((f, i) => ton(f, i * .1, .09, 'square', .04)), para: () => { ton(988, 0, .07, 'square', .05); ton(1319, .07, .2, 'square', .05); },
};

/* ===== akış: oyundan çıkınca bekleyen her şey durur ===== */
let NO = 0; const iptal = new Set(); const IPTAL = { iptal: 1 };
const bekle = f => new Promise((t, x) => { const n = NO; iptal.add(x); f(v => { iptal.delete(x); if (n === NO) t(v); }); });
const dur = ms => bekle(t => setTimeout(t, ms));
const durdur = () => { NO++; Kulak.kapat(); const a = [...iptal]; iptal.clear(); a.forEach(x => x(IPTAL)); };
const oynat = f => { durdur(); f().catch(e => { if (e !== IPTAL) { if (!e.ag) console.error(e); harita(); tost(e.ag ? 'İnternete ulaşılamadı. Bağlantıyı açıp yeniden dene.' : 'Bir şey ters gitti. Haritaya dönüldü.'); } }); };
function dongu(f) { const n = NO; let don = false, o = performance.now(); const g = t => { if (don || n !== NO) return; f(Math.min(.05, (t - o) / 1000)); o = t; requestAnimationFrame(g); }; requestAnimationFrame(g); return () => { don = true; }; }
const oyna = (e, k, o) => e.animate(k, { easing: 'ease-out', ...o, duration: RM ? 1 : o.duration });

/* ===== parçacıklar ===== */
const fx = $('#fx'), cx = fx.getContext('2d'); let P = [], fxA = false; const RENK = ['#ffd043', '#ff6a4d', '#2f8cf0', '#33b35a', '#ea4f93', '#fff'];
function boy() { const d = Math.min(2, devicePixelRatio || 1); fx.width = innerWidth * d; fx.height = innerHeight * d; cx.setTransform(d, 0, 0, d, 0, 0); }
function sac(x, y, n = 16, h = 260, c = RENK) { if (RM) return; for (let i = 0; i < n; i++) { const a = Math.random() * 6.28, v = h * (.35 + Math.random() * .8); P.push({ x, y, u: Math.cos(a) * v, v: Math.sin(a) * v - h * .4, r: 4 + Math.random() * 6, c: c[Math.random() * c.length | 0], o: 1, k: Math.random() * 6 }); } fxBas(); }
function konfeti() { if (RM) return; for (let i = 0; i < 90; i++) P.push({ x: Math.random() * innerWidth, y: -20 - Math.random() * innerHeight * .5, u: (Math.random() - .5) * 60, v: 120 + Math.random() * 160, r: 5 + Math.random() * 6, c: RENK[i % 5], o: 2.4, k: Math.random() * 6, hafif: 1 }); fxBas(); }
function fxBas() { if (fxA) return; fxA = true; let o = performance.now(); const g = t => { const d = Math.min(.04, (t - o) / 1000); o = t; cx.clearRect(0, 0, innerWidth, innerHeight); P = P.filter(p => (p.o -= d * 1.25) > 0 && p.y < innerHeight + 30);
  for (const p of P) { p.x += p.u * d; p.y += p.v * d; if (!p.hafif) p.v += 620 * d; p.k += d * 7; cx.save(); cx.globalAlpha = Math.min(1, p.o); cx.translate(p.x, p.y); cx.rotate(p.k); cx.fillStyle = p.c; cx.fillRect(-p.r / 2, -p.r / 3, p.r, p.r * .66); cx.restore(); }
  if (P.length) requestAnimationFrame(g); else { fxA = false; cx.clearRect(0, 0, innerWidth, innerHeight); } }; requestAnimationFrame(g); }
const orta = e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; };
/* bir resmi bir yerden bir yere yay çizerek uçurur */
async function ucur(src, a, b, ms = 480, bb = 70) {
  const i = document.createElement('img'); i.src = src; i.style.cssText = `position:fixed;left:0;top:0;width:${bb}px;height:${bb}px;z-index:45`; document.body.append(i);
  const h = bb / 2, m = [(a[0] + b[0]) / 2, Math.min(a[1], b[1]) - 70], k = (p, s) => `translate(${p[0] - h}px,${p[1] - h}px) scale(${s})`;
  await oyna(i, [{ transform: k(a, 1) }, { transform: k(m, 1.15) }, { transform: k(b, .35) }], { duration: ms, easing: 'ease-in-out' }).finished.catch(() => {}); i.remove();
}

/* ===== küçük bildirimler ===== */
let tostZ; function tost(m) { const t = $('#tost'); t.textContent = m; t.className = $('#sahne').hidden ? '' : 'ust'; t.hidden = false; clearTimeout(tostZ); tostZ = setTimeout(() => t.hidden = true, 2600); }
let bildZ; function bildir(w, d, ms = 1100) { const b = $('#bild'); b.className = d ? 'd' : 'y'; b.innerHTML = `${res(w)}<div><b>${w}</b><span>${W[w].t}</span></div>`; b.hidden = false; oyna(b, [{ opacity: 0, scale: .6 }, { opacity: 1, scale: 1.06 }, { opacity: 1, scale: 1 }], { duration: 220 }); clearTimeout(bildZ); bildZ = setTimeout(() => b.hidden = true, ms); }
const takim = () => ({ sapka: S.sapka, gozluk: S.gozluk, renk: S.renk, cik: S.cik.slice(-3).map(k => RES[k]).filter(Boolean) });
const CIK = { c_unicorn: 'Tek boynuz', c_dragon: 'Ejderha', c_rocket: 'Roket', c_ufo: 'Uçan daire', c_trex: 'T-Rex', c_dino: 'Uzun boyun', c_panda: 'Panda', c_fox: 'Tilki', c_owl: 'Baykuş', c_penguin: 'Penguen', c_flamingo: 'Flamingo', c_butterfly: 'Kelebek', c_bee: 'Arı', c_ladybug: 'Uğur böceği', c_pizza: 'Pizza', c_donut: 'Halka tatlı', c_lolipop: 'Lolipop', c_guitar: 'Gitar', c_drum: 'Davul', c_skate: 'Kaykay', c_chute: 'Paraşüt', c_carousel: 'Atlıkarınca', c_castle: 'Kale', c_rainbow: 'Gökkuşağı', c_polar: 'Kutup ayısı', c_kanga: 'Kanguru', c_hamster: 'Hamster', c_seal: 'Fok', c_balon: 'Uçan balon', c_paten: 'Paten', c_kek: 'Kek', c_flamenko: 'Pinyata', c_koala: 'Koala', c_tiger: 'Kaplan', c_parrot: 'Papağan', c_peacock: 'Tavus kuşu', c_whale: 'Mavi balina', c_shark: 'Köpek balığı', c_crab: 'Yengeç', c_snail: 'Salyangoz', c_hedgehog: 'Kirpi', c_squirrel: 'Sincap', c_sloth: 'Tembel hayvan', c_camel: 'Deve', c_zebra: 'Zebra', c_robot: 'Robot', c_astro: 'Astronot', c_planet: 'Gezegen', c_comet: 'Kuyruklu yıldız', c_heli: 'Helikopter', c_tractor: 'Traktör', c_racecar: 'Yarış arabası', c_train2: 'Buharlı tren', c_sail: 'Kano', c_kite: 'Uçurtma', c_yoyo: 'Yoyo', c_puzzle: 'Yapboz', c_magic: 'Sihirli değnek', c_trophy: 'Kupa', c_medal: 'Madalya', c_ice: 'Dondurma', c_melon: 'Karpuz', c_straw: 'Çilek', c_popcorn: 'Patlamış mısır', c_cactus: 'Kaktüs', c_clover: 'Yonca', c_snowman: 'Kardan adam', c_ferris: 'Dönme dolap', c_mosque: 'Cami', c_trumpet: 'Trompet' };
const sesDgm = '<button class="ses" aria-label="Yeniden dinle">' + SES_SVG + '</button>';

/* ===== harita ===== */
const ARALIK = 158, UST = 92;
const DISLI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"><circle cx="12" cy="12" r="3.2"/><path d="M10.300 3h3.400l.5 2.600 2 .9 2.300-1.400 2.300 2.400-1.500 2.200.8 2 2.600.6v3.300l-2.600.5-.8 2 1.500 2.200-2.300 2.400-2.300-1.500-2 .9-.5 2.500h-3.400l-.5-2.500-2-.9-2.300 1.500-2.300-2.400 1.500-2.200-.8-2L1.300 15.600v-3.300l2.600-.6.8-2-1.500-2.200 2.300-2.400 2.300 1.400 2-.9z" transform="translate(0 -1.950)"/></svg>';
function hud() {
  $('#hud').innerHTML = `<div class="rozet">${res('bag')}${bilinen().length}<small>/ ${TOPLAM}</small></div>${S.seri > 1 && S.gun >= bugun() - 1 ? `<div class="rozet" title="Arka arkaya gün">${res('_fire')}${S.seri}</div>` : ''}<div class="rozet">${res('_coin')}${S.para}</div><button class="yuv" id="ayr" aria-label="Ayarlar">${DISLI}</button>`; $('#ayr').onclick = ayarlar; const g = gv(), b = g.al.reduce((x, y) => x + y, 0), q = $('#gorB'); q.classList.toggle('hzr', b === 3 && !g.sn); q.innerHTML = `<img src="i/_gift.webp" alt=""><b>${g.sn ? 'Tamam' : b + ' / 3'}</b>`; q.onclick = gorevler;
}
const DENIZ = [[0, 'Resimli Deniz', '#1aa3b1', '#0c7284'], [20, 'Keşif Denizi', '#2f9fc4', '#1f7299'], [28, 'Günlük Deniz', '#3d86c6', '#285f9f'], [42, 'Cümle Denizi', '#6a78c9', '#4a549f'], [56, 'Ustalar Denizi', '#8d6cc0', '#57407f']], TABELA = 96;
let YER = [];
function haritaCiz() {
  hud(); const d = $('#dunya'), g = d.clientWidth || 360, n = biten(), N = ADALAR.length, yer = YER = [...ADALAR, 0].map((_, i) => [g / 2 + (i === N ? 0 : Math.sin(i * 1.05 + .4) * Math.min(g * .27, 170)), UST + i * ARALIK + (i === N ? 40 : 0) + DENIZ.filter((x, j) => j && i >= x[0]).length * TABELA]), son = yer[N][1] + 170, sinir = DENIZ.map(x => x[0] ? yer[x[0]][1] - TABELA - 40 : 0);
  $('#deniz').style.background = `linear-gradient(${DENIZ.map((x, j) => `${x[2]} ${sinir[j] + (j ? 60 : 0)}px,${x[3]} ${(sinir[j + 1] || son) - 60}px`).join(',')})`;
  d.style.height = son + 'px';
  let yol = `M${yer[0]}`; for (let i = 1; i < yer.length; i++) { const [a, b] = [yer[i - 1], yer[i]]; yol += ` C${a[0]} ${a[1] + 90} ${b[0]} ${b[1] - 90} ${b[0]} ${b[1]}`; }
  const dalga = Array.from({ length: N * 2 }, (_, i) => { const x = (i * 137) % g, y = 30 + i * (son / N / 2); return `M${x} ${y}q9-7 18 0t18 0`; }).join('');
  d.innerHTML = `<svg class="rota" aria-hidden="true"><path d="${dalga}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".22"/><path d="${yol}" fill="none" stroke="#fff5df" stroke-width="7" stroke-linecap="round" stroke-dasharray="2 20" opacity=".85"/></svg>`
    + ADALAR.map((_, i) => i % 2 || Math.abs(i - n) < 2 && n ? '' : `<img class="sus" src="i/_d${i / 2 % 7}.webp" alt="" style="left:${Math.max(4, Math.min(g - 66, g - yer[i][0] - 31 + (yer[i][0] > g / 2 ? -26 : 26)))}px;top:${yer[i][1] + 84}px">`).join('')
    + ADALAR.map((a, i) => { const y = S.lv[i], k = i > n; const al = y && altinMi(i); return `<button class="ada ${al ? 'altin' : ''} ${k ? 'kilit' : ''} ${i === n ? 'sira' : ''}" data-i="${i}" style="left:${yer[i][0]}px;top:${yer[i][1] - 40}px" aria-label="${a.ad}${k ? ', kilitli' : ''}">${kara(k ? '#5f9ea0' : al ? '#ffcf3d' : a.renk)}<img class="res" src="i/${a.ik}.webp" alt="">${k ? sis : ''}<b>${a.ad}</b><span class="yld">${y ? [1, 2, 3].map(s => `<img src="i/_star.webp" alt="" class="${s > y ? 'yok' : ''}">`).join('') : ''}</span></button>`; }).join('')
    + DENIZ.map((x, j) => j ? `<div class="tabela ${n < x[0] ? 'kap' : ''}" style="top:${sinir[j] + 18}px">${j + 1}. ${x[1]}</div>` : '').join('')
    + `<button class="ada ${n < N ? 'kilit' : S.final ? '' : 'sira'}" id="kaleA" style="left:${yer[N][0]}px;top:${yer[N][1] - 40}px" aria-label="Unutkan'ın kalesi">${kara('#8f7bb0')}<img class="res" src="i/_kale.webp" alt=""><b>Unutkan'ın kalesi</b></button>`
    + `<div id="bavH">${bavi('', takim())}</div>`;
  $('#bavH').onclick = baviSor; $('#kaleA').onclick = () => n < N ? tost(`Kale için ${N - n} ada daha kurtarılmalı`) : S.final ? diploma() : kale(); const b = yer[n], bh = $('#bavH'); bh.style.left = (b[0] > g / 2 ? Math.max(2, b[0] - 168) : Math.min(g - 94, b[0] + 74)) + 'px'; bh.style.top = b[1] - 62 + 'px';
  $$('.ada[data-i]', d).forEach(e => e.onclick = () => adaTik(+e.dataset.i)); anaDgm();
}
function anaDgm() {
  const a = $('#ana'), z = zamani(), n = biten(); a.className = 'dgm';
  $('#kalan').hidden = !(z.length && S.sav === bugun()); $('#kalan').textContent = `Unutkan'ın elinde ${z.length} kelime daha var, onları da koru`;
  if (z.length && S.sav !== bugun()) { a.classList.add('savun'); a.innerHTML = `Kelimelerini koru<small>Unutkan ${z.length} kelimene göz dikti</small>`; a.onclick = savun; }
  else if (n < ADALAR.length) { const c = S.cur && S.cur.ada === n; const o = c ? DURAK(n).indexOf(S.cur.st) : 0; a.innerHTML = `${o > 0 ? 'Devam et' : 'Oyna'}<small>${ADALAR[n].ad}${o > 0 ? `, ${o + 1}. durak` : ''}</small>`; a.onclick = () => adaOyna(n, c ? S.cur.st : ''); }
  else if (!S.final) { a.innerHTML = `Son düello<small>Unutkan'ın kalesi seni bekliyor</small>`; a.onclick = kale; }
  else { a.innerHTML = 'Yıldırım turu<small>Bütün adalar kurtarıldı</small>'; a.onclick = yildirim; }
}
function harita(kay = true) { durdur(); $('#sahne').hidden = true; $('#harita').hidden = false; $('#alan').innerHTML = ''; $('#arka').innerHTML = ''; $('#bild').hidden = true; haritaCiz(); if (kay) kaydirAda(); }
function kaydirAda() { const n = biten(), k = $('#kaydir'); k.scrollTop = n ? $('#kapak').offsetHeight + YER[n][1] - k.clientHeight / 2 : 0; }
function adaTik(i) {
  const n = biten(); if (i > n) return tost(`Sırada ${ADALAR[n].ad} var`);
  if (i === n) return $('#ana').click();
  pencere(ADALAR[i].ad, `<p>Kurtardığın kelimeler. Dokun, dinle.</p>${kelimeler(ADALAR[i].k.map(k => k[0]))}<br><button class="dgm" id="a1" style="width:100%">Baştan oyna</button><br><button class="dgm beyaz" id="a2" style="width:100%">Yalnız düelloyu oyna</button>`);
  $('#a1').onclick = () => { $('#pen').hidden = true; adaOyna(i, '', true); }; $('#a2').onclick = () => { $('#pen').hidden = true; adaOyna(i, 'd', true); };
}

/* ===== sahne ===== */
const alan = $('#alan'); let R = null;
function sahneAc(renk, tur, adimSay) { $('#harita').hidden = true; $('#sahne').hidden = false; $('#tost').hidden = true; $('#arka').innerHTML = manzara(renk, tur); $('#yol').innerHTML = '<i></i>'.repeat(adimSay); $('#kombo').className = 'rozet'; }
const ilerle = (i, d) => { const e = $$('#yol i')[i]; if (e) e.style.setProperty('--d', d * 100 + '%'); };
const adim = i => { R.adim = i; $$('#yol i').forEach((_, j) => ilerle(j, j < i ? 1 : 0)); };
function puan(w, ok) {
  if (ok) { R.kombo++; R.dogru++; const p = R.kombo >= 5 ? 2 : 1; R.para += p; S.para += p; fxs.dogru(R.kombo - 1); if (!R.savun && R.esk.includes(w) && S.w[w] && S.w[w].d <= bugun() && !R.dus.has(w)) { R.dus.add(w); hatirla(w, true); } } else { R.kombo = 0; R.yanlis++; R.zayif[w] = (R.zayif[w] || 0) + 1; fxs.yanlis(); if (!R.savun && S.w[w] && !R.dus.has(w)) { R.dus.add(w); S.w[w].s = Math.max(1, S.w[w].s - 1); S.w[w].d = Math.min(S.w[w].d, bugun() + 1); } }
  try { navigator.vibrate && navigator.vibrate(ok ? 12 : [30, 40, 30]); } catch (e) {}
  const k = $('#kombo'); k.innerHTML = `${res('_fire')}${R.kombo}`; k.classList.toggle('var', R.kombo > 1); if (ok && R.kombo > 1) { k.classList.remove('zip'); void k.offsetWidth; k.classList.add('zip'); }
  if (ok) cosku(R.kombo); gorevSay(ok ? 1 : 0, R.kombo, 0);
}
const COS = { 5: 'Harika!', 10: 'Ateş gibi!', 15: 'Durdurulamıyor!', 20: 'Efsane!', 30: 'Kelime ustası!', 40: 'İnanılmaz!', 50: 'Unutkan ağlıyor!' };
function cosku(k) { if (!COS[k]) return; const e = document.createElement('div'); e.className = 'cosku'; e.innerHTML = `${COS[k]}<small>${k} doğru üst üste</small>`; $('#sahne').append(e); [0, .07, .14, .21].forEach((t, i) => ton(NOTA[i * 2 + 1], .15 + t, .18, 'triangle', .12)); sac(innerWidth / 2, innerHeight * .24, 34, 420); oyna(e, [{ transform: 'translate(-50%,0) scale(.3) rotate(-12deg)', opacity: 0 }, { transform: 'translate(-50%,0) scale(1.12) rotate(-4deg)', opacity: 1, offset: .25 }, { transform: 'translate(-50%,0) scale(1) rotate(-4deg)', opacity: 1, offset: .8 }, { transform: 'translate(-50%,-50px) scale(.9) rotate(-4deg)', opacity: 0 }], { duration: 1250 }).finished.catch(() => {}).then(() => setTimeout(() => e.remove(), RM ? 900 : 0)); }
/* yanlış bilinen kelime iki soru sonra yeniden gelir ve iki kez doğru bilinmeden bırakmaz; sor(kelime, sıra, son) */
async function sirala(liste, sor, bar = [0, liste.length]) {
  const q = [...liste], borc = {}; let b = bar[0], i = 0; const geri = w => q.splice(Math.min(2, q.length), 0, w);
  while (q.length) { const w = q.shift(); alan.dataset.soru = w; const son = !(borc[w] > 1);
    if (await sor(w, i++, son)) { if (borc[w]) borc[w]--; if (son) ilerle(R.adim, ++b / bar[1]); else geri(w); } else { borc[w] = 2; geri(w); } }
}
const ESG = ['two to too', 'four for', 'I eye', 'son sun', 'buy by bye', 'write right', 'here hear', 'meet meat', 'no know', 'wear where', 'May may', 'whether weather', 'hi high', 'our hour', 'past pass'].map(x => x.split(' '));      // aynı okunan kelimeler aynı soruda yan yana gelmez
const uyar = (a, b) => a !== b && W[a].t !== W[b].t && !(YAKIN[a] || []).includes(b) && !ESG.some(g => g.includes(a) && g.includes(b));
function celdir(w, n) { const o = x => uyar(w, x); let a = kar(R.gor.filter(o)); const ek = l => { if (a.length < n) a = a.concat(kar(l.filter(x => o(x) && !a.includes(x)))); }; ek(bilinen().filter(x => HAM[x])); ek(ADALAR[W[w].ada].k.map(k => k[0])); return a.slice(0, n); }
function eskiler(n, h) {
  const b = bugun(), l = kar(bilinen().filter(w => !h.includes(w))).sort((x, y) => (S.w[y].d <= b) - (S.w[x].d <= b) || S.w[x].s - S.w[y].s || S.w[x].d - S.w[y].d), g = new Set(), a = [];
  for (const w of l) { if (a.length === n) break; if (g.size === 4 && !g.has(W[w].ada)) continue; g.add(W[w].ada); a.push(w); } return kar(a);
}
const yeniR = o => ({ gor: [], esk: [], dus: new Set(), kombo: 0, dogru: 0, yanlis: 0, para: 0, zayif: {}, ilk: {}, adim: 0, ...o });
async function hazirla(l, c) { const g = [...new Set(l.map(w => W[w].ada))]; try { await Promise.all([...g.map(i => paket(i).catch(() => paket(i))), ...(cumleli(c) ? [cpaket(c).catch(() => cpaket(c))] : [])]); } catch (e) { throw { ag: 1 }; } await Promise.race([Promise.all(l.map(w => sesAl(w).catch(() => {}))), new Promise(t => setTimeout(t, 2500))]); }
async function onYukle() { const n = biten(); if (S.cik.length) paket('c').then(() => { if (!$('#harita').hidden) haritaCiz(); }).catch(() => {}); for (const i of [...new Set([n, ...zamani().slice(0, 15).map(w => W[w].ada), n - 1, n + 1])].filter(i => ADALAR[i])) await paket(i).catch(() => {}); if (cumleli(n)) await cpaket(n).catch(() => {}); }

/* ===== tanışma: gör, dinle, söyle, bavula koy ===== */
async function tanis(l) {
  let i = 0; await mikHazir();
  for (const w of l) {
    const dl = dinler(); alan.innerHTML = `<div class="nokta">${l.map((_, j) => `<i class="${j <= i ? 't' : ''}"></i>`).join('')}</div><div class="kk hop">${res(w)}<div class="en">${w}</div><div class="ok">okunuşu: ${W[w].o}</div><div class="tr">${W[w].t}</div>${W[w].c ? `<button class="cml" aria-label="Cümleyi dinle">${SES_SVG}<span><b>${W[w].c.replace('[', '<mark>').replace(']', '</mark>')}</b><br>${W[w].ct}</span></button>` : '<div style="height:10px"></div>'}${sesDgm}</div><p class="yonerge">${dl ? 'Dinle, sonra sen söyle.' : 'Dinle, yüksek sesle söyle, sonra bavula koy.'}</p><div class="tnalt"><div class="bv">${bavi('ac', takim())}</div><div class="tns"><button class="dgm" id="kn" disabled>${dl ? 'Dinle' : 'Söyledim, bavula koy'}</button></div></div>`;
    const kk = $('.kk', alan), b = $('#kn'); oyna(kk, [{ transform: 'translateY(40px) scale(.9)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 260 });
    if (W[w].c) { kk.classList.add('c'); $('.cml', kk).onclick = () => soyle('#' + w); } $('.ses', alan).onclick = () => soyle(w); setTimeout(async () => { const n = NO; await soyle(w); if (W[w].c && n === NO && kk.isConnected && !b.dataset.g) { await new Promise(t => setTimeout(t, 250)); if (n === NO && kk.isConnected && !b.dataset.g) soyle('#' + w); } }, 260); if (!dl) setTimeout(() => b.disabled = false, 900);
    if (dl) { await dur(1000); b.dataset.g = 1; await tekrarla(w, $('.tns', alan), $('.yonerge', alan), 2); } else await bekle(t => b.onclick = t); b.disabled = true; b.dataset.g = 1; const im = $('img', kk), bv = $('.bavi', alan), [x, y] = orta(bv); im.style.visibility = 'hidden';
    await ucur(im.src, orta(im), [x, y - 6], 430, 120); fxs.ham(); bv.classList.remove('ac'); bv.classList.add('ye'); sac(x, y - 10, 8, 160); await dur(420); i++;
  }
}

/* ===== söyleyerek: mikrofon kelimeyi dinler, doğru mu oyun karar verir ===== */
const MIK_SVG = '<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><rect x="8.5" y="2.5" width="7" height="12" rx="3.5" fill="currentColor"/><path d="M5 11.5a7 7 0 0 0 14 0M12 18.5V22"/></svg>';
let susk = false;      // "Şimdi konuşamam": sayfa yenilenene kadar
const dinler = () => Kulak.VAR && S.mik !== 0 && !susk && Kulak.hazir;
const olur = p => bekle(t => p.then(v => t({ v }), h => t({ h })));
const adasi = w => ADALAR[W[w].ada].k.map(k => k[0]);
/* İlk seferde izin ister, motoru indirir. Sonra: dinleme hazırsa true. */
async function mikHazir() {
  if (!Kulak.VAR || S.mik === 0 || susk) return false; if (S.mik === 1 && Kulak.hazir) return true;
  const m = document.createElement('div'); m.className = 'mko'; alan.append(m); const son = v => { m.remove(); return v; };
  if (S.mik !== 1) {
    m.innerHTML = `<div class="mkk hop"><div class="bv">${bavi('ac', takim())}</div><h2>Bavi seni dinlesin mi?</h2><p>Kelimeyi sen söyle, doğru mu oyun baksın. Sesin bu cihazdan çıkmaz, kaydedilmez.</p><button class="dgm" data-m="1">${MIK_SVG}Mikrofonu aç</button><button class="mkl" data-m="0">Şimdi konuşamam</button></div>`;
    if (await bekle(t => $$('button', m).forEach(b => b.onclick = () => t(b.dataset.m === '0')))) { susk = true; return son(false); }
    $('p', m).textContent = 'Tarayıcı sorarsa mikrofona izin ver.'; $$('button', m).forEach(b => b.disabled = true); const r = await olur(Kulak.izin()); Kulak.kapat();
    if (r.h) { susk = true; son(); tost(r.h.name === 'NotFoundError' ? 'Bu cihazda mikrofon bulunamadı. Harflerle devam edelim.' : 'Mikrofon izni verilmedi. Harflerle devam edelim.'); return false; }
    S.mik = 1; kaydet();
  }
  if (Kulak.hazir) return son(true);
  m.innerHTML = `<div class="mkk"><div class="bv">${bavi('', takim())}</div><h2>Bavi kulaklarını açıyor</h2><div class="cbk"><i></i></div><p>Yalnız ilk seferde iner, yaklaşık 8 MB.</p><button class="mkl">Beklemeden devam et</button></div>`; const ci = $('.cbk i', m), z = setInterval(() => m.isConnected ? ci.style.width = Kulak.yuzde + '%' : clearInterval(z), 200);
  const r = await bekle(t => { $('button', m).onclick = () => t({ v: false }); Kulak.yukle().then(() => t({ v: true }), h => t({ h })); }); clearInterval(z); son();
  if (r.h) { susk = true; console.warn(r.h); tost('Dinleme bölümü inemedi. Şimdilik harflerle devam edelim.'); return false; } return r.v;
}
/* Tek deneme. Döner: { d: 'dogru' | 'yanlis' | 'sessiz' | 'gec' | 'kapat', duydum } */
async function soylet(w, kutu, hak, gec) {
  kutu.innerHTML = `<div class="mkt"><button class="dgm mkb">${MIK_SVG}<b>Bas ve söyle</b></button><div class="mka">${gec ? '<button class="mkl" data-m="gec">Bilemedim</button>' : ''}<button class="mkl" data-m="kapat">Şimdi konuşamam</button></div></div>`; const b = $('.mkb', kutu), y = $('b', b), alt = $$('.mkl', kutu); b.focus({ preventScroll: true });
  const s = await bekle(t => { b.onclick = () => t('ses'); alt.forEach(x => x.onclick = () => t(x.dataset.m)); }); if (s !== 'ses') { if (s === 'kapat') susk = true; return { d: s }; }
  if (calan) try { calan.stop(); } catch (e) {} b.classList.add('d'); y.textContent = 'Dinliyorum'; alt.forEach(x => x.disabled = true); b.onclick = () => Kulak.tamam(); await dur(140);
  const r = await olur(Kulak.dinle(ac(), v => b.style.setProperty('--d', v), () => {})); b.classList.remove('d'); b.onclick = null;
  if (r.h) { susk = true; tost('Mikrofon açılamadı. Harflerle devam edelim.'); return { d: 'kapat' }; } if (typeof r.v === 'string') return { d: 'sessiz' };
  b.disabled = true; y.textContent = 'Bakıyorum'; const k = await olur(Kulak.bak(r.v, w, adasi(w), hak)); if (k.h) { console.warn(k.h); susk = true; tost('Dinleme bölümü durdu. Harflerle devam edelim.'); return { d: 'kapat' }; }
  return { d: k.v.ok ? 'dogru' : k.v.sessiz ? 'sessiz' : 'yanlis', duydum: k.v.duydum };
}
const DUYMADIM = 'Sesini duyamadım. Biraz yaklaş, daha yüksek söyle.';
/* Yeni kelimeyi duyup tekrar etme: iki denemede olmazsa takılmadan geçer. */
async function tekrarla(w, kutu, yon, hakki) {
  let y = 0, z = 0; for (;;) {
    const r = await soylet(w, kutu, y || hakki < 2 ? 1 : 0, false); if (r.d === 'kapat') return; if (r.d === 'dogru') { yon.textContent = 'Doğru söyledin!'; S.para++; R.para++; fxs.dogru(3); const [a, b] = orta(kutu); sac(a, b, 14, 260); await dur(420); return; }
    if (r.d === 'sessiz') { if (++z > 2) return; yon.textContent = DUYMADIM; continue; } if (++y >= hakki) { yon.textContent = 'Olsun, birazdan yine deneriz.'; await dur(900); return; } yon.textContent = 'Tam olmadı. Dinle, bir daha söyle.'; $$('button', kutu).forEach(x => x.disabled = true); await olur(soyle(w));
  }
}

/* ===== balon patlat ===== */
async function balon(l) {
  alan.innerHTML = '<div class="sor hop"></div><p class="yonerge"></p><div class="oyun gok"></div>'; const sor = $('.sor', alan), yon = $('.yonerge', alan), gok = $('.oyun', alan);
  await sirala(l, async (w, no) => {
    const ses = no % 2 === 1 && S.ses, ops = kar([w, ...celdir(w, 4)]); let ok = true, kilit = false, t = Math.random() * 9;
    sor.innerHTML = ses ? sesDgm + '<b class="uz">Duyduğun hangisi?</b>' : `${res(w)}<b class="${W[w].t.length > 11 ? 'uz' : ''}">${W[w].t}</b>`;
    yon.textContent = ses ? 'Dinle, doğru resmin balonunu patlat.' : 'İngilizcesi hangi balonda? Patlat.';
    if (ses) { $('.ses', sor).onclick = () => soyle(w); soyle(w); }
    oyna(sor, [{ transform: 'scale(.8)' }, { transform: 'scale(1.05)' }, { transform: 'none' }], { duration: 260 });
    const g = gok.clientWidth, h = gok.clientHeight, ser = g < 470 ? 3 : 4, aralik = Math.max(118, h * .27), tur = Math.max(ops.length * aralik, h + 160), c0 = Math.random() * 6 | 0;
    gok.innerHTML = ops.map((o, i) => `<button class="balon" data-w="${o}" aria-label="${ses ? W[o].t : o}">${balonSVG(c0 + i)}<span style="${ses ? '' : `font-size:${o.length > 9 ? 15 : o.length > 8 ? 17 : o.length > 6 ? 20 : 25}px`}">${ses ? `${res(o)}${et(o)}` : o}</span></button>`).join('');
    const B = $$('.balon', gok).map((e, i) => ({ e, i, x: (i * (ser === 3 ? 2 : 3) % ser + .5) * g / ser - 54, y: RM ? 10 + Math.floor(i / ser) * 150 : h * .3 + i * aralik }));
    const don = dongu(d => { t += d; for (const b of B) { if (!RM) { b.y -= h / 8.5 * d * (kilit === 2 ? 5 : 1); if (b.y < -150) b.y += tur; } b.e.style.transform = `translate(${b.x + (RM ? 0 : Math.sin(t * 1.3 + b.i * 2) * 7)}px,${b.y}px)`; } });
    await bekle(bit => B.forEach(b => b.e.onpointerdown = b.e.onclick = async ev => {
      ev.preventDefault(); if (kilit || b.bos) return; const o = b.e.dataset.w;
      if (o === w) { kilit = 2; const [x, y] = orta(b.e); b.e.style.visibility = 'hidden'; fxs.pat(); sac(x, y - 20, 22, 300); puan(w, ok); bildir(w, true, 1000); if (!ses) soyle(w); setTimeout(bit, 950); }
      else { ok = false; b.bos = true; kilit = 1; puan(w, false); b.e.classList.add('bos'); $('span', b.e).innerHTML = ses ? `<b style="font-size:22px">${o}</b>` : `${res(o)}${et(o)}`; soyle(o); sor.classList.add('sars'); setTimeout(() => { sor.classList.remove('sars'); kilit = false; if (ses) soyle(w); }, 1100); }
    })); don(); gok.innerHTML = ''; return ok;
  });
}

/* ===== Bavi'yi besle: duyduğunu yürüyen banttan seç ===== */
async function besle(l) {
  const bh = 'min(150px,18vh)';
  alan.innerHTML = `<p class="yonerge">Bavi acıktı. Ne istediğini dinle, banttan seç.</p><div class="oyun"><div class="bant"></div><div class="bant"></div><div class="baloncuk hop" style="bottom:calc(${bh}*1.3 + 8px)">${sesDgm}<b></b><button class="yz">Yazısını göster</button></div><div class="bvb" style="width:${bh}">${bavi('', takim())}</div></div>`;
  const bl = $$('.bant', alan), bub = $('.baloncuk', alan), yz = $('.yz', bub), tx = $('b', bub), bv = $('.bavi', alan); let w0 = l[0];
  $('.ses', bub).onclick = () => soyle(w0); yz.onclick = () => goster();
  const goster = () => { tx.textContent = w0; yz.hidden = true; };
  await sirala(l, async w => {
    w0 = w; tx.textContent = ''; yz.hidden = false; if (!S.ses) goster(); let ok = true, kilit = false, t = 0; const ops = kar([w, ...celdir(w, 5)]), g = bl[0].clientWidth;
    bl.forEach((b, r) => b.innerHTML = ops.filter((_, i) => i % 2 === r).map(o => `<button class="tabak" data-w="${o}" aria-label="${W[o].t}">${res(o)}${et(o)}</button>`).join(''));
    const T = bl.flatMap((b, r) => $$('.tabak', b).map((e, i, a) => ({ e, r, i, n: a.length }))), koy = () => T.forEach(p => { const L = RM ? g : Math.max(g + 122, p.n * 150), k = ((p.i + .25) * L / p.n + (RM ? 0 : (p.r ? 1 : -1) * 52 * t)); p.e.style.transform = `translateX(${((k % L) + L) % L - (RM ? 0 : 116)}px)`; });
    koy(); const don = dongu(d => { if (kilit !== 2) t += d; koy(); }); soyle(w);
    await bekle(bit => T.forEach(p => p.e.onpointerdown = p.e.onclick = async ev => {
      ev.preventDefault(); if (kilit) return; const o = p.e.dataset.w, im = $('img', p.e);
      if (o === w) { kilit = 2; bv.classList.add('ac'); im.style.visibility = 'hidden'; const [x, y] = orta(bv); await ucur(im.src, orta(im), [x, y], 400); bv.classList.remove('ac'); bv.classList.add('ye'); fxs.ham(); puan(w, ok); sac(x, y, 14, 220); goster(); bildir(w, true, 1000); soyle(w); setTimeout(() => { bv.classList.remove('ye'); bit(); }, 1000); }
      else { ok = false; kilit = 1; puan(w, false); goster(); bildir(o, false, 1200); soyle(o); bub.style.animation = 'none'; oyna(bv, [{ transform: 'none' }, { transform: 'rotate(-7deg)' }, { transform: 'rotate(7deg)' }, { transform: 'none' }], { duration: 400 }); p.e.style.opacity = .35; setTimeout(() => { kilit = false; soyle(w); }, 1300); }
    })); don(); return ok;
  });
}

/* ===== hafıza kartları ===== */
async function hafiza(l) {
  const c = [...new Set(l)].slice(0, 6), ks = kar(c.flatMap(w => [{ w, en: 1 }, { w, en: 0 }])), sut = innerWidth > 560 ? 4 : ks.length > 8 ? 3 : 2;
  alan.innerHTML = `<p class="yonerge">İngilizcesiyle resmini bul, eşleştir.</p><div class="kartlar" style="grid-template-columns:repeat(${sut},minmax(0,1fr))">${ks.map((k, i) => `<button class="kart" data-i="${i}" aria-label="Kapalı kart">${kartSirt}<span class="on">${k.en ? `<span style="${k.w.length > 8 ? 'font-size:.78em' : ''}">${k.w}</span>` : `${res(k.w)}${et(k.w)}`}</span></button>`).join('')}</div>`;
  let ac1 = null, kilit = false, bul = 0;
  const cevir = async (e, a) => { e.classList.add('don'); await new Promise(t => setTimeout(t, RM ? 1 : 130)); e.classList.toggle('acik', a); e.classList.remove('don'); };
  await bekle(bit => $$('.kart', alan).forEach(e => e.onclick = async () => {
    const k = ks[e.dataset.i]; if (kilit || e.classList.contains('acik') || e === ac1) return; const once = ac1; if (once) kilit = true; else ac1 = e; fxs.cevir(); if (k.en) soyle(k.w); await cevir(e, true); e.ariaLabel = k.en ? k.w : W[k.w].t;
    if (!once) return; const o = ks[once.dataset.i];
    if (o.w === k.w) { if (!k.en) soyle(k.w); setTimeout(() => { puan(k.w, true); [e, once].forEach(x => { const [a, b] = orta(x); sac(a, b, 12, 220); x.classList.add('tamam'); }); bildir(k.w, true, 900); ilerle(R.adim, ++bul / c.length); ac1 = null; kilit = false; if (bul === c.length) setTimeout(bit, 950); }, 520); }
    else setTimeout(async () => { fxs.cevir(); await Promise.all([cevir(e, false), cevir(once, false)]); [e, once].forEach(x => x.ariaLabel = 'Kapalı kart'); ac1 = null; kilit = false; }, 1050);
  }));
}

/* ===== harflerden kurma (tren ve düelloda ortak) ===== */
function harfKur(w, vg, hr, dekoy) {
  const abc = w === 'I' ? 'AEOU' : 'aeioumnrtslpdbc', ek = kar([...abc].filter(c => !w.includes(c))).slice(0, dekoy), T = kar([...w.split(''), ...ek]); let p = 0, hata = 0, bu = 0;
  vg.innerHTML = [...w].map(() => '<span class="vg"></span>').join(''); hr.innerHTML = T.map(c => `<button class="hrf" data-c="${c}">${c}</button>`).join('');
  return bekle(bit => {
    const bas = b => { if (!b || p >= w.length) return; if (b.dataset.c === w[p]) { b.classList.add('git'); const v = vg.children[p]; v.textContent = w[p]; v.classList.add('dolu'); oyna(v, [{ transform: 'scale(1.35)' }, { transform: 'none' }], { duration: 170 }); fxs.harf(p); p++; bu = 0; $$('.ipucu', hr).forEach(x => x.classList.remove('ipucu')); if (p === w.length) { removeEventListener('keydown', tus); bit(hata); } }
      else { hata++; bu++; fxs.yanlis(); b.classList.remove('sars'); void b.offsetWidth; b.classList.add('sars'); if (bu >= 2) $$('.hrf', hr).find(x => !x.classList.contains('git') && x.dataset.c === w[p])?.classList.add('ipucu'); } };
    const no = NO, tus = e => { if (no !== NO) return removeEventListener('keydown', tus); if (e.key.length === 1 && !e.ctrlKey && !e.metaKey) { const c = e.key.toLowerCase(), v = $$('.hrf', hr).filter(x => !x.classList.contains('git')), b = v.find(x => x.dataset.c === w[p] && w[p].toLowerCase() === c) || v.find(x => x.dataset.c.toLowerCase() === c); if (b) bas(b); } };
    addEventListener('keydown', tus); $$('.hrf', hr).forEach(b => b.onclick = () => bas(b));
  });
}
async function tren(l) {
  alan.innerHTML = '<div class="sor hop"></div><p class="yonerge">İngilizcesini hatırla, harfleri vagonlara diz.</p><div class="oyun" style="display:flex;flex-direction:column;justify-content:space-evenly;overflow:visible"><div class="tren"></div><div class="harfler"></div></div>'; const sor = $('.sor', alan), tr = $('.tren', alan), hr = $('.harfler', alan); let i = 0;
  await sirala(l, async w => {
    const r = BRENK[i++ % BRENK.length][1]; tr.style.setProperty('--vr', r); sor.innerHTML = `${res(w)}<b class="${W[w].t.length > 11 ? 'uz' : ''}">${W[w].t}</b>${sesDgm}`; $('.ses', sor).onclick = () => soyle(w);
    tr.innerHTML = lokomotif(r) + '<div class="vagonlar" style="flex:0 1 ' + w.length * 56 + 'px"></div>'; oyna(tr, [{ transform: 'translateX(110%)' }, { transform: 'none' }], { duration: 480 });
    const h = await harfKur(w, $('.vagonlar', tr), hr, w.length > 7 ? 1 : 2), ok = h < 2; puan(w, ok); bildir(w, ok, 1300); soyle(w); hr.innerHTML = ''; await dur(620); fxs.duduk();
    oyna(tr, [{ transform: 'none' }, { transform: 'translateX(-125%)' }], { duration: 760, easing: 'ease-in', fill: 'forwards' }); await dur(760); tr.getAnimations().forEach(a => a.cancel()); tr.innerHTML = ''; return ok;
  });
}

/* ===== yutulan harf: yeni kelime görülür görülmez akıldan tamamlanır ===== */
async function pekis(l) {
  alan.innerHTML = `<div class="sor hop"></div><p class="yonerge">Unutkan harfleri yutmuş! Eksik harfi bul.</p><div class="oyun yut"><div class="eksik"></div><div class="harfler"></div><div class="yu">${unutkan('gul')}</div></div>`; const sor = $('.sor', alan), ek = $('.eksik', alan), hr = $('.harfler', alan), un = $('.unut', alan);
  await sirala(kar(l), async w => {
    const n = w.length, bos = kar([...w].map((_, i) => i)).slice(0, n < 4 ? 1 : n < 7 ? 2 : 3).sort((a, b) => a - b); let hata = 0; sor.innerHTML = `${res(w)}<b class="${W[w].t.length > 11 ? 'uz' : ''}">${W[w].t}</b>`;
    ek.innerHTML = [...w].map((c, i) => `<span class="${bos.includes(i) ? 'b' : ''}">${bos.includes(i) ? '' : c}</span>`).join(''); ek.style.fontSize = `min(${n > 9 ? 7.4 : n > 8 ? 9 : n > 6 ? 11 : 14}vw, ${n > 9 ? 44 : 64}px)`;
    for (const p of bos) {
      const k = ek.children[p]; k.classList.add('s'); const c = w[p], bk = c !== c.toLowerCase(), es = ('aeiou'.includes(c.toLowerCase()) ? 'aeiou' : 'bcdfghklmnprstvwy')[bk ? 'toUpperCase' : 'toString']();
      hr.innerHTML = kar([c, ...kar([...es].filter(x => x !== c)).slice(0, 3)]).map(x => `<button class="hrf" data-c="${x}">${x}</button>`).join('');
      await bekle(bit => $$('.hrf', hr).forEach(b => b.onclick = () => { if (b.dataset.c === c) { $$('.hrf', hr).forEach(x => x.onclick = null); k.textContent = c; k.classList.remove('s'); k.classList.add('d'); fxs.harf(p); const [x, y] = orta(k); sac(x, y, 8, 180); oyna(k, [{ transform: 'translateY(90px) scale(.3)' }, { transform: 'translateY(-10px) scale(1.2)' }, { transform: 'none' }], { duration: 260 }); setTimeout(bit, 200); } else { hata++; fxs.yanlis(); b.style.visibility = 'hidden'; oyna(un, [{ transform: 'none' }, { transform: 'scale(1.12) rotate(5deg)' }, { transform: 'none' }], { duration: 300 }); } }));
    }
    const ok = !hata; puan(w, ok); hr.innerHTML = ''; soyle(w); await dur(850); return ok;
  });
}

/* ===== yıkık köprü: adaya geçmek için eski kelimeler ===== */
async function kopru(l) {
  const n = l.length; alan.innerHTML = `<p class="yonerge">Köprü yıkık! Eski kelimeleri hatırla, tahtaları diz.</p><div class="kop">${kopruSVG}<div class="tahtalar">${'<i></i>'.repeat(n)}</div><div class="kb">${bavi('', takim())}</div></div><div class="sor hop dsor"></div><p class="yonerge y2"></p><div class="cv"></div>`;
  const kb = $('.kb', alan), t = $$('.tahtalar i', alan), git = i => { kb.style.left = i < 0 ? '9%' : i >= n ? '91%' : 21 + (i + .5) * 58 / n + '%'; oyna($('.bavi', kb), [{ transform: 'none' }, { transform: 'translateY(-34px) rotate(8deg)' }, { transform: 'none' }], { duration: 420 }); }; let c = 0; kb.style.left = '9%';
  await sirala(l, async (w, i, son) => { const ok = await soruSor(w, i % 3 === 1 ? 1 : 0); puan(w, ok); if (!ok) { await ogret(w); return ok; } soyle(w); if (son) { const e = t[c]; e.classList.add('v'); oyna(e, [{ transform: 'translateY(-90px) rotate(20deg)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 260 }); ton(200, .18, .12, 'square', .06, 120); await dur(270); git(c++); } await dur(560); return ok; });
  git(n); fxs.bayram(); await dur(900);
}

/* ===== Bavi koşuyor: üç kapıdan doğru kelimenin kapısı ===== */
async function kosu(l) {
  alan.innerHTML = `<div class="sor hop"></div><p class="yonerge"></p><div class="oyun yolk"><canvas></canvas><div class="kapilar"></div><div class="bk">${bavi('kos', takim())}</div></div>`;
  const sor = $('.sor', alan), yon = $('.yonerge', alan), yk = $('.yolk', alan), cv = $('canvas', yk), kp = $('.kapilar', yk), bk = $('.bk', yk), c = cv.getContext('2d'), g = yk.clientWidth, h = yk.clientHeight, dp = Math.min(2, devicePixelRatio || 1), uf = h * .13, ser = Math.min(g * .335, 200);
  cv.width = g * dp; cv.height = h * dp; c.scale(dp, dp); const agac = new Image(), cic = new Image(); agac.src = 'i/tree.webp'; cic.src = 'i/_d7.webp';
  let yol = 0, hiz = 0, d = 9, sec = null, K = [], hedef = 1; const olc = x => 1 / (1 + x), yy = x => uf + (h * .9 - uf) * olc(x);
  const renk = ADALAR[W[l[l.length - 1]].ada].renk;
  const ciz = () => {
    c.clearRect(0, 0, g, h); c.fillStyle = renk; c.fillRect(0, uf, g, h - uf);
    for (let i = 14; i >= 0; i--) { const a = i * .5 - yol % 1 * .5 + (Math.floor(yol) % 2 ? .0 : 0), k = i + Math.floor(yol); if (k % 2) continue; const y1 = yy(Math.max(-.2, a)), y2 = yy(Math.max(-.2, a + .5)); c.fillStyle = 'rgba(255,255,255,.16)'; c.fillRect(0, y2, g, y1 - y2); }
    const w0 = ser * 1.62, alt = (h - uf) / (h * .9 - uf); c.fillStyle = '#7a6799'; c.beginPath(); c.moveTo(g / 2 - 5, uf); c.lineTo(g / 2 + 5, uf); c.lineTo(g / 2 + w0 * alt, h); c.lineTo(g / 2 - w0 * alt, h); c.fill();
    c.fillStyle = '#fff5df'; for (const s of [-1, 1]) { c.beginPath(); c.moveTo(g / 2 + s * 5, uf); c.lineTo(g / 2 + s * w0 * alt, h); c.lineTo(g / 2 + s * w0 * alt * 1.05, h); c.fill(); }
    for (let i = 12; i >= 0; i--) { const a = i * .5 - yol % 1 * .5, y1 = yy(Math.max(-.1, a)), y2 = yy(a + .22), s1 = olc(Math.max(-.1, a)), s2 = olc(a + .22); for (const s of [-.5, .5]) { c.beginPath(); c.moveTo(g / 2 + s * ser * s1 - 3 * s1, y1); c.lineTo(g / 2 + s * ser * s1 + 3 * s1, y1); c.lineTo(g / 2 + s * ser * s2 + 2 * s2, y2); c.lineTo(g / 2 + s * ser * s2 - 2 * s2, y2); c.fill(); } }
    for (let i = 7; i >= 0; i--) { const a = i * 1 - yol * .5 % 1, k = i + Math.floor(yol * .5), s = olc(Math.max(-.3, a)), im = k % 3 ? agac : cic, b = (k % 3 ? 120 : 60) * s; if (a > -.3 && im.complete && im.naturalWidth) for (const t of [-1, 1]) c.drawImage(im, g / 2 + t * (w0 * 1.35 + (k * 37 % 40)) * s - b / 2, yy(a) - b * .92, b, b); }
    K.forEach((e, i) => { const s = olc(d); e.style.transform = `translate(${g / 2 + (i - 1) * ser * s - ser / 2}px,${yy(d) - 128}px) scale(${s})`; e.style.opacity = d > 3 ? 0 : 1; });
  };
  const don = dongu(t => { const dv = hiz * t; yol += dv * 2; if (K.length) d = Math.max(sec === null ? .22 : .06, d - dv); if (K.length && sec === null && d <= .22) hiz = 0; ciz(); }); bk.style.left = g / 2 + 'px';
  const tus = e => { const i = { ArrowLeft: 0, ArrowUp: 1, ArrowDown: 1, ArrowRight: 2, 1: 0, 2: 1, 3: 2 }[e.key]; if (i !== undefined && K[i]) K[i].click(); }; addEventListener('keydown', tus);
  try { await sirala(l, async (w, no) => {
    const ses = no % 3 === 2 && S.ses, ops = kar([w, ...celdir(w, 2)]), t0 = Math.max(2.6, 4.6 - R.kombo * .09); sor.innerHTML = ses ? sesDgm + '<b class="uz">Duyduğun hangisi?</b>' : `${res(w)}<b class="${W[w].t.length > 11 ? 'uz' : ''}">${W[w].t}</b>`; yon.textContent = 'Doğru kapıya dokun, Bavi oradan geçsin.'; if (ses) { $('.ses', sor).onclick = () => soyle(w); soyle(w); }
    oyna(sor, [{ transform: 'scale(.8)' }, { transform: 'scale(1.05)' }, { transform: 'none' }], { duration: 240 });
    kp.innerHTML = ops.map((o, i) => `<button class="kapi" data-w="${o}" style="width:${ser}px;--kr:${BRENK[(no + i * 2) % 6][1]}" aria-label="${ses ? W[o].t : o}"><span style="font-size:${o.length > 9 ? 15 : o.length > 7 ? 18 : o.length > 5 ? 22 : 27}px">${ses ? `${res(o)}${et(o)}` : o}</span></button>`).join(''); K = $$('.kapi', kp); sec = null; d = 1; hiz = .78 / t0; if (RM) { d = .22; hiz = 0; } ciz();
    const kap = await bekle(t => K.forEach((e, i) => e.onpointerdown = e.onclick = ev => { ev.preventDefault(); if (sec === null) t(i); })), erken = d > .55; sec = kap; bk.style.left = g / 2 + (kap - 1) * ser * .88 + 'px'; hiz = Math.max(.8, (d - .06) / .45); fxs.cevir();
    await bekle(t => { const z = setInterval(() => { if (d <= .061) { clearInterval(z); t(); } }, 30); setTimeout(() => { clearInterval(z); t(); }, 1500); });
    const e = K[kap], ok = ops[kap] === w, [x, y] = orta(e); K = []; hiz = 1;
    if (ok) { fxs.pat(); sac(x, y, 30, 380); puan(w, true); if (erken) { S.para++; R.para++; const u = document.createElement('div'); u.className = 'arti'; u.innerHTML = `Hızlı! ${res('_coin')}+1`; yk.append(u); oyna(u, [{ transform: 'translate(-50%,0)', opacity: 1 }, { transform: 'translate(-50%,-70px)', opacity: 0 }], { duration: 900 }); setTimeout(() => u.remove(), 880); } kp.innerHTML = ''; oyna($('.bavi', bk), [{ transform: 'none' }, { transform: 'translateY(-60px) rotate(14deg)' }, { transform: 'none' }], { duration: 480 }); if (!ses) soyle(w); await dur(720); }
    else { hiz = 0; puan(w, false); kp.innerHTML = ''; oyna($('.bavi', bk), [{ transform: 'none' }, { transform: 'rotate(180deg) scale(.8)' }, { transform: 'rotate(360deg)' }], { duration: 620 }); bildir(w, false, 1700); soyle(w); await dur(1750); }
    hiz = 1; bk.style.left = g / 2 + 'px'; return ok;
  }); } finally { removeEventListener('keydown', tus); don(); }
}

/* ===== hangisi kayıp: aklında tut, Unutkan birini çalsın ===== */
async function kayip(l) {
  alan.innerHTML = `<p class="yonerge"></p><div class="oyun kyp"><div class="izg"></div><div class="cv"></div><div class="ucan" hidden>${unutkan('gul')}</div></div>`; const yon = $('.yonerge', alan), iz = $('.izg', alan), cv = $('.cv', alan), uc = $('.ucan', alan);
  await sirala([...new Set(l)], async (w, no) => {
    const n = Math.min(6, 4 + (no > 0) + (no > 2)), g = kar([w, ...celdir(w, n - 1)]); iz.style.gridTemplateColumns = `repeat(${g.length === 4 ? 2 : 3},minmax(0,1fr))`; yon.textContent = 'Kelimeleri aklında tut. Unutkan birini çalacak!';
    iz.innerHTML = g.map(o => `<button class="kc" data-w="${o}">${res(o)}<b style="${o.length > 8 ? 'font-size:15px' : ''}">${o}</b></button>`).join(''); $$('.kc', iz).forEach((e, i) => { e.onclick = () => soyle(e.dataset.w); oyna(e, [{ transform: 'scale(0)' }, { transform: 'scale(1.08)' }, { transform: 'none' }], { duration: 200 + i * 60 }); });
    cv.innerHTML = '<p class="ipu">Dokunursan okunuşunu duyarsın.</p><button class="dgm" disabled>Ezberledim</button>'; const b = $('.dgm', cv); setTimeout(() => b.disabled = false, 1100); await bekle(t => b.onclick = t);
    cv.innerHTML = ''; uc.hidden = false; fxs.gul(); const u = oyna(uc, [{ transform: 'translate(-120%,10%)' }, { transform: 'translate(0,-12%)' }, { transform: 'translate(130%,10%)' }], { duration: 1050, easing: 'ease-in-out' }); await dur(RM ? 60 : 480);
    iz.innerHTML = kar(g).map(o => o === w ? `<div class="kc yok">${kartSirt}</div>` : `<div class="kc">${res(o)}${et(o)}</div>`).join(''); await dur(RM ? 60 : 560); uc.hidden = true; yon.textContent = 'Hangisi çalındı?';
    cv.innerHTML = `<div class="sec">${kar([w, ...kar(g.filter(o => o !== w)).slice(0, 3)]).map(o => `<button data-w="${o}">${o}</button>`).join('')}</div>`;
    const s = await bekle(t => $$('.sec button', cv).forEach(x => x.onclick = () => t(x))), ok = s.dataset.w === w; $$('.sec button', cv).forEach(x => { x.onclick = null; if (x.dataset.w === w) x.classList.add('dgr'); }); if (!ok) s.classList.add('yns');
    puan(w, ok); const y = $('.yok', iz); y.outerHTML = `<div class="kc gel">${res(w)}<b>${w}</b></div>`; const [x, yy] = orta($('.gel', iz)); if (ok) sac(x, yy, 22, 300); soyle(w); await dur(ok ? 950 : 1700); return ok;
  });
}

/* ===== Bavi'nin listesi: duyduğun sırayla dokun ===== */
async function liste(l) {
  l = [...new Set(l)]; alan.innerHTML = `<p class="yonerge"></p><div class="oyun lst"><div class="yuva"></div><div class="izg"></div><div class="lalt"><div class="bv">${bavi('', takim())}</div><button class="dgm beyaz">Yeniden dinle</button></div></div>`;
  const yon = $('.yonerge', alan), yv = $('.yuva', alan), iz = $('.izg', alan), bv = $('.bavi', alan), yn = $('.lalt .dgm', alan), TUR = l.length < 5 ? [2, 2, 3, 3] : [2, 3, 3, 4]; let q = [];
  for (let t = 0; t < TUR.length; t++) {
    const a = []; while (a.length < TUR[t]) { if (!q.length) q = kar(l); let i = q.findIndex(w => a.every(x => uyar(x, w))); if (i < 0) i = q.findIndex(w => !a.includes(w)); if (i < 0) { q = kar(l); continue; } a.push(q.splice(i, 1)[0]); }
    alan.dataset.liste = a.join(','); const ops = kar([...a, ...celdir(a[0], 12).filter(o => !a.includes(o) && a.every(x => uyar(x, o)))].slice(0, 6)); let ipucu = false, tamam = false;
    iz.innerHTML = ops.map(o => `<button class="kc" data-w="${o}">${res(o)}${et(o)}</button>`).join(''); const B = $$('.kc', iz);
    while (!tamam) {
      yv.innerHTML = a.map(w => `<span>${ipucu ? `<b>${w}</b>` : ''}</span>`).join(''); yon.textContent = `Bavi ${a.length} kelime söyleyecek. Dinle, sırasını aklında tut.`; iz.classList.add('bek'); yn.disabled = true; await dur(500);
      const cal = async () => { iz.classList.add('bek'); yn.disabled = true; for (let i = 0; i < a.length; i++) { const e = yv.children[i]; e.classList.add('s'); bv.classList.add('ac'); if (!S.ses) e.innerHTML = `<b>${a[i]}</b>`; const s = soyle(a[i]); await dur(S.ses ? 850 : 1200); await s; if (!S.ses && !ipucu) e.innerHTML = ''; bv.classList.remove('ac'); e.classList.remove('s'); await dur(170); } iz.classList.remove('bek'); yn.disabled = false; yon.textContent = 'Şimdi aynı sırayla dokun.'; };
      await cal(); let p = 0; const bs = $$('span', yv); yn.onclick = async () => { if (p) return; const n = NO; await cal().catch(() => {}); if (n !== NO) return; };
      const ok = await bekle(bit => B.forEach(e => e.onclick = () => { if (iz.classList.contains('bek')) return; const o = e.dataset.w; if (o === a[p]) { puan(o, true); const s = bs[p]; s.innerHTML = `${res(o)}<b>${o}</b>`; s.classList.add('d'); const [x, y] = orta(s); sac(x, y, 10, 200); soyle(o); if (++p === a.length) { iz.classList.add('bek'); setTimeout(() => bit(true), 700); } } else { iz.classList.add('bek'); puan(a[p], false); e.classList.add('sars'); setTimeout(() => e.classList.remove('sars'), 450); bildir(o, false, 1200); soyle(o); setTimeout(() => bit(false), 1300); } }));
      if (ok) { tamam = true; bv.classList.add('ye'); fxs.ham(); await dur(500); bv.classList.remove('ye'); } else ipucu = true;
    }
    ilerle(R.adim, (t + 1) / TUR.length);
  }
}

/* ===== perde: şıksız, akıldan ===== */
async function perde(l) {
  alan.innerHTML = `<div class="sor hop"></div><p class="yonerge"></p><div class="oyun prd"><div class="shn"><div class="yzi"></div><i class="sl"></i><i class="sg"></i><b class="kr"></b></div><div class="bv">${bavi('', takim())}</div></div><div class="pdg"></div>`;
  const sor = $('.sor', alan), yon = $('.yonerge', alan), sh = $('.shn', alan), yz = $('.yzi', alan), dg = $('.pdg', alan), bv = $('.bavi', alan);
  await mikHazir(); const dus = new Set();
  await sirala(l, async w => {
    const ses = dinler() && !dus.has(w); sh.classList.remove('ac'); dg.classList.toggle('hd', !ses); dg.innerHTML = ''; await dur(RM ? 20 : 260); sor.innerHTML = `${res(w)}<b class="${W[w].t.length > 11 ? 'uz' : ''}">${W[w].t}</b>`; yz.innerHTML = `<b style="${w.length > 9 ? 'font-size:32px' : ''}">${w}</b><span>okunuşu: ${W[w].o}</span>`;
    oyna(sor, [{ transform: 'scale(.8)' }, { transform: 'scale(1.05)' }, { transform: 'none' }], { duration: 240 }); let ok = null;
    if (ses) { let y = 0, z = 0; yon.textContent = 'İngilizcesi neydi? Bas ve söyle, Bavi dinliyor.';
      while (ok === null) { const r = await soylet(w, dg, y, true); if (r.d === 'dogru') ok = true; else if (r.d === 'gec') ok = false; else if (r.d === 'kapat' || r.d === 'sessiz' && ++z > 2) break; else if (r.d === 'sessiz') yon.textContent = DUYMADIM; else if (++y > 1) { ok = false; dus.add(w); } else { fxs.yanlis(); oyna(sh, [{ transform: 'none' }, { transform: 'translateX(-9px)' }, { transform: 'translateX(8px)' }, { transform: 'none' }], { duration: 260 }); yon.textContent = (r.duydum ? `“${r.duydum}” duydum. ` : 'Bu değil gibi. ') + 'Bir daha düşün, bir daha söyle.'; } }
    }
    if (ok === null) { yon.textContent = 'İngilizcesini harflerden kur, perde açılsın.'; dg.classList.add('hd'); dg.innerHTML = '<div class="duz"><div class="vagonlar"></div></div><div class="harfler"></div>'; ok = await harfKur(w, $('.vagonlar', dg), $('.harfler', dg), w.length > 7 ? 0 : w.length > 5 ? 1 : 2) < 2; }
    dg.innerHTML = ''; sh.classList.add('ac'); [0, .06, .12].forEach((t, i) => ton(300 + i * 120, t, .1, 'sine', .1)); soyle(w); yon.textContent = ok ? ses && !dg.classList.contains('hd') ? 'Doğru söyledin!' : 'Doğru!' : 'Cevap buydu. Dinle, birazdan yine soracağım.'; puan(w, ok);
    if (ok) { const [x, y] = orta(sh); sac(x, y, 26, 380); [0, .09, .16, .25, .31].forEach(t => ton(1500 + Math.random() * 900, t, .05, 'square', .025)); oyna(bv, [{ transform: 'none' }, { transform: 'translateY(-26px) rotate(-8deg)' }, { transform: 'none' }], { duration: 380 }); await dur(900); } else await dur(2100);
    return ok;
  });
}

/* ===== bavulumu topladım: her turda bir kelime daha ===== */
async function topla(l) {
  l = [...new Set(l)]; const z = []; for (const w of kar(l)) if (z.length < 5 && z.every(x => uyar(x, w))) z.push(w);
  alan.innerHTML = `<p class="yonerge"></p><div class="oyun tpl"><div class="yuva"></div><div class="tb">${bavi('', takim())}</div><div class="cv"></div></div>`; const yon = $('.yonerge', alan), yv = $('.yuva', alan), cv = $('.cv', alan), bv = $('.bavi', alan); alan.dataset.liste = z.join(',');
  const koy = async w => { cv.innerHTML = `<div class="kp hop">${res(w)}<div><b>${w}</b><span>${W[w].t}</span></div></div>`; const k = $('.kp', cv); oyna(k, [{ transform: 'scale(.6)', opacity: 0 }, { transform: 'scale(1.05)', opacity: 1 }, { transform: 'none' }], { duration: 260 }); bv.classList.add('ac'); const s = soyle(w); await dur(S.ses ? 950 : 1500); await s; await dur(250); const i = $('img', k); await ucur(i.src, orta(i), orta(bv), 420, 90); bv.classList.remove('ac'); bv.classList.add('ye'); fxs.ham(); cv.innerHTML = ''; await dur(420); bv.classList.remove('ye'); };
  for (let n = 1; n <= z.length; n++) {
    const a = z.slice(0, n); yv.innerHTML = a.map(() => '<span></span>').join(''); yon.textContent = n === 1 ? 'Bavulumu topladım, içine ilk eşyayı koydum…' : 'Bavula bir şey daha giriyor…'; await koy(z[n - 1]); let tamam = false;
    while (!tamam) {
      yon.textContent = n === 1 ? 'Bavulda ne var?' : `Bavulda ${n} şey var. Baştan sırayla say.`; yv.innerHTML = a.map(() => '<span></span>').join(''); const ops = kar([...a, ...celdir(a[0], 14).filter(o => !a.includes(o) && a.every(x => uyar(x, o)))].slice(0, 6)); let p = 0;
      cv.innerHTML = `<div class="sec uc">${ops.map(o => `<button data-w="${o}" style="${o.length > 8 ? 'font-size:17px' : ''}">${o}</button>`).join('')}</div>`;
      const h = await bekle(bit => $$('.sec button', cv).forEach(b => b.onclick = () => { if (p >= n || b.classList.contains('git')) return; const o = b.dataset.w; if (o === a[p]) { puan(o, true); b.classList.add('git'); const s = yv.children[p]; s.innerHTML = `${res(o)}<b>${o}</b>`; s.classList.add('d'); const [x, y] = orta(s); sac(x, y, 9, 200); soyle(o); if (++p === n) setTimeout(() => bit(null), 620); } else { const d = a[p]; p = 99; puan(d, false); b.classList.add('yns'); b.classList.add('sars'); setTimeout(() => bit(d), 500); } }));
      if (h === null) { tamam = true; bv.classList.add('dans'); await dur(420); bv.classList.remove('dans'); }
      else { yon.textContent = 'Karıştı! Bavulu açıp bir daha bakalım.'; bv.classList.add('ac'); cv.innerHTML = ''; for (let i = 0; i < n; i++) { const s = yv.children[i]; s.className = 'd s'; s.innerHTML = `${res(a[i])}<b>${a[i]}</b>`; const k = soyle(a[i]); await dur(S.ses ? 650 : 1000); await k; s.className = 'd'; } await dur(500); bv.classList.remove('ac'); }
    }
    ilerle(R.adim, n / z.length);
  }
}

/* ===== cümle oyunları (cümleli adalar) ===== */
const cml = w => { const m = W[w].c.match(/^(.*)\[(.+)\](.*)$/); return { on: m[1], b: m[2], son: m[3], duz: m[1] + m[2] + m[3] }; };
async function cumle(l) {
  alan.innerHTML = `<p class="yonerge">Unutkan, Bavi'nin cümlesinden bir kelime kaptı!</p><div class="oyun cum"><div class="hop ctr"></div><div class="cbl"></div><div class="cki"><div class="bv">${bavi('', takim())}</div><div class="un">${unutkan('gul')}</div></div><div class="ucs"></div></div>`;
  const tr = $('.ctr', alan), bl = $('.cbl', alan), uc = $('.ucs', alan), bv = $('.bavi', alan), un = $('.unut', alan);
  await sirala(l, async w => {
    const c = cml(w), y = [...new Set(W[w].cy)].filter(x => x !== c.b).slice(0, 2); if (y.length < 2) y.push(...celdir(w, 4).filter(x => !y.includes(x)).slice(0, 2 - y.length));
    tr.textContent = W[w].ct; bl.innerHTML = `${c.on}<span class="bslk">${'&nbsp;'.repeat(Math.max(4, c.b.length))}</span>${c.son}`; bl.style.fontSize = c.duz.length > 34 ? '21px' : ''; un.classList.add('gul'); oyna(bl, [{ transform: 'scale(.85)' }, { transform: 'scale(1.03)' }, { transform: 'none' }], { duration: 240 });
    uc.innerHTML = kar([c.b, ...y]).map(o => `<button data-o="${o}">${o}</button>`).join(''); const b = await bekle(t => $$('button', uc).forEach(x => x.onclick = () => t(x))), ok = b.dataset.o === c.b; $$('button', uc).forEach(x => { x.onclick = null; if (x.dataset.o === c.b) x.classList.add('dgr'); }); if (!ok) b.classList.add('yns');
    puan(w, ok); const k = $('.bslk', bl); k.textContent = c.b; k.classList.add(ok ? 'd' : 'y'); oyna(k, [{ transform: 'translateY(60px) scale(.6)' }, { transform: 'scale(1.15)' }, { transform: 'none' }], { duration: 260 }); if (ok) { const [x, y] = orta(k); sac(x, y, 14, 240); un.classList.remove('gul'); } else fxs.gul();
    bv.classList.add('ac'); const s = soyle('#' + w); await dur(S.ses ? 700 : 1300); await s; bv.classList.remove('ac'); await dur(ok ? 350 : 1000); return ok;
  });
}
async function cumleKur(l) {
  const say = w => cml(w).duz.split(' ').length; l = [...l.filter(w => say(w) > 2 && say(w) < 8), ...l.filter(w => say(w) < 3 || say(w) > 7)].slice(0, 5);
  alan.innerHTML = '<p class="yonerge">Kelimeleri sırayla diz, cümleyi kur.</p><div class="oyun ckr"><div class="hop ctr"></div><div class="csr"></div><div class="ctas"></div><button class="dgm beyaz">Cümleyi dinle</button></div>'; const tr = $('.ctr', alan), sr = $('.csr', alan), ts = $('.ctas', alan), dn = $('.dgm', alan);
  await sirala(l, async w => {
    const T = cml(w).duz.split(' '); let p = 0, hata = 0, bu = 0; tr.innerHTML = `${res(w)}<span>${W[w].ct}</span>`; sr.innerHTML = T.map(() => '<span></span>').join(''); ts.innerHTML = kar(T).map(t => `<button data-t="${t}">${t}</button>`).join(''); dn.onclick = () => soyle('#' + w); dn.disabled = !S.ses;
    if (T.length > 1 && [...ts.children].every((e, i) => e.dataset.t === T[i])) ts.append(ts.firstChild);
    await bekle(bit => $$('button', ts).forEach(b => b.onclick = () => { if (b.classList.contains('git')) return; if (b.dataset.t === T[p]) { b.classList.add('git'); const e = sr.children[p]; e.textContent = T[p]; e.classList.add('d'); oyna(e, [{ transform: 'scale(1.3)' }, { transform: 'none' }], { duration: 170 }); fxs.harf(p); p++; bu = 0; $$('.ipucu', ts).forEach(x => x.classList.remove('ipucu')); if (p === T.length) bit(); } else { hata++; bu++; fxs.yanlis(); b.classList.remove('sars'); void b.offsetWidth; b.classList.add('sars'); if (bu > 1) $$('button', ts).find(x => !x.classList.contains('git') && x.dataset.t === T[p])?.classList.add('ipucu'); } }));
    const ok = hata < 2; puan(w, ok); const [x, y] = orta(sr); sac(x, y, 18, 300); const s = soyle('#' + w); await dur(S.ses ? 700 : 1100); await s; await dur(400); return ok;
  });
}

/* ===== sürpriz sandık ===== */
async function sandik() {
  await paket('c').catch(() => {}); const yok = Object.keys(CIK).filter(k => !S.cik.includes(k)), k = yok.length && RES.c_panda ? kar(yok)[0] : null, al = 15 + (Math.random() * 6 | 0) * 5; let n = 0;
  alan.innerHTML = '<div class="sonuc sand"><h2>Sürpriz sandık!</h2><button class="kutu" aria-label="Sandığı aç"><img src="i/_gift.webp" alt=""></button><p>Açılana kadar dokun</p></div>'; const b = $('.kutu', alan);
  await bekle(t => b.onclick = () => { if (n > 3) return; n++; ton(300 + n * 120, 0, .12, 'square', .07); const [x, y] = orta(b); sac(x, y, 8 + n * 5, 240 + n * 40); oyna(b, [{ transform: 'none' }, { transform: `rotate(${n % 2 ? 14 : -14}deg) scale(${1 + n * .08})` }, { transform: `scale(${1 + n * .05})` }], { duration: 220 }); if (n === 4) setTimeout(t, 260); });
  if (k) S.cik.push(k); S.para += al; R.para += al; kaydet(); fxs.bayram(); konfeti();
  alan.innerHTML = `<div class="sonuc"><h2>${k ? 'Yeni çıkartma!' : 'Altın çıktı!'}</h2>${k ? `<img class="cks" src="${RES[k]}" alt=""><p>${CIK[k]}. Bavi'nin üstüne yapıştı.</p>` : `<img class="cks" src="i/_coin.webp" alt="">`}<div class="rozet">${res('_coin')}+${al}</div><div class="bv">${bavi('dans', takim())}</div><button class="dgm">Harika!</button></div>`; await bekle(t => $('.dgm', alan).onclick = t);
}

/* ===== ortak soru: 0 seçerek, 1 duyarak, 2 harflerden kurarak ===== */
async function soruSor(w, tur) {
  const sor = $('.sor', alan), yon = $('.y2', alan), cv = $('.cv', alan); if (tur === 1 && !S.ses) tur = 0;
  sor.innerHTML = tur === 1 ? sesDgm + '<b class="uz">Duyduğun hangisi?</b>' : `${res(w)}<b class="${W[w].t.length > 11 ? 'uz' : ''}">${W[w].t}</b>`; yon.textContent = tur === 2 ? 'İngilizcesini harflerden kur.' : tur === 1 ? '' : 'İngilizcesi hangisi?';
  if (tur === 1) { $('.ses', sor).onclick = () => soyle(w); soyle(w); }
  if (tur === 2) { cv.innerHTML = '<div class="duz"><div class="vagonlar" style="margin-bottom:18px"></div></div><div class="harfler"></div>'; return await harfKur(w, $('.vagonlar', cv), $('.harfler', cv), w.length > 7 ? 0 : w.length > 5 ? 1 : 2) < 2; }
  cv.innerHTML = `<div class="sec">${kar([w, ...celdir(w, 3)]).map(o => `<button data-w="${o}">${tur ? `${res(o)}${et(o)}` : o}</button>`).join('')}</div>`;
  const b = await bekle(t => $$('.sec button', cv).forEach(b => b.onclick = () => t(b))); $$('.sec button', cv).forEach(x => { x.onclick = null; if (x.dataset.w === w) x.classList.add('dgr'); }); if (b.dataset.w !== w) { b.classList.add('yns'); await dur(600); return false; } return true;
}
async function ogret(w) { const sor = $('.sor', alan), cv = $('.cv', alan); sor.innerHTML = `${res(w)}<div><b>${w}</b><div style="font-weight:700;line-height:1.15">${W[w].t}<br><span style="color:var(--soluk)">okunuşu: ${W[w].o}</span></div></div>${sesDgm}`; $('.ses', sor).onclick = () => soyle(w); $('.y2', alan).textContent = 'Yüksek sesle söyle. Bu kelime birazdan yine gelecek.'; cv.innerHTML = `<button class="dgm" style="width:100%"${dinler() ? ' disabled>Dinle' : '>Aklıma yazdım'}</button>`; soyle(w); await dur(700); if (dinler()) { $('.y2', alan).textContent = 'Dinle, sonra sen söyle. Bu kelime birazdan yine gelecek.'; await tekrarla(w, cv, $('.y2', alan), 1); } else await bekle(t => $('button', cv).onclick = t); }

/* ===== Unutkan'la düello: önce seçerek ve duyarak, kızınca harf harf akıldan ===== */
const LAF = ['Unuttun işte!', 'O kelime benim!', 'Hah, kaptım!', 'Aklından uçtu!'];
async function duello(l, harf) {
  const n = l.length + harf.length; alan.innerHTML = `<div class="arena"><div class="can">${'<i></i>'.repeat(n)}</div><div class="bv">${bavi('', takim())}</div><div class="un">${unutkan()}</div></div><div class="sor hop dsor"></div><p class="yonerge y2"></p><div class="cv"></div>`;
  const un = $('.unut', alan), bv = $('.bavi', alan), can = $$('.can i', alan); let c = n;
  const laf = m => { $('.laf', alan)?.remove(); const e = document.createElement('div'); e.className = 'laf'; e.textContent = m; $('.arena', alan).append(e); setTimeout(() => e.remove(), 1700); };
  const vurus = asama => async (w, i, son) => {
    if (R.esk.includes(w) && asama === 1) laf('Bak, eski kelime!'); const tur = asama === 2 ? 2 : i >= l.length ? 0 : [0, 1, 0, 0, 1][i % 5], ok = await soruSor(w, tur); if (R.ilk[w] !== false) R.ilk[w] = ok; puan(w, ok);
    if (ok) { if (tur !== 1) soyle(w); await ucur('i/_star.webp', orta(bv), orta(un), 330, 56); fxs.vur(); const [x, y] = orta(un); sac(x, y, 16, 280); oyna(un, [{ transform: 'none' }, { transform: 'translateX(22px) rotate(9deg) scale(.92)' }, { transform: 'none' }], { duration: 320 }); if (son) can[--c].classList.add('g'); else laf('Bir daha bil bakalım!'); if (son && i % 3 === 2) laf(kar(['Ah!', 'Nasıl bildin?', 'Geri ver onu!'])[0]); await dur(560); }
    else { un.classList.add('gul'); fxs.gul(); laf(kar(LAF)[0]); await dur(200); await ogret(w); un.classList.remove('gul'); }
    return ok;
  };
  laf('Kelimelerimi vermem!'); un.classList.add('gul'); fxs.gul(); await dur(900); un.classList.remove('gul'); await sirala(l, vurus(1), [0, n]);
  if (harf.length) { $('.sor', alan).innerHTML = '<b class="uz">Unutkan çok kızdı!</b>'; $('.y2', alan).textContent = 'Artık seçenek yok, harf harf akıldan.'; $('.cv', alan).innerHTML = ''; $('.un', alan).classList.add('kizgin'); $('#sahne').classList.add('simsek'); laf('Yeter! Çok kızdım!'); ton(90, 0, .7, 'sawtooth', .14, 45); oyna(alan, [{ transform: 'none' }, { transform: 'translate(-8px,5px)' }, { transform: 'translate(9px,-5px)' }, { transform: 'translate(-6px,3px)' }, { transform: 'none' }], { duration: 480 }); await dur(1500); $('#sahne').classList.remove('simsek'); await sirala(harf, vurus(2), [l.length, n]); }
  laf('Kaçıyorum!'); fxs.vur(); oyna(un, [{ transform: 'none' }, { transform: 'translate(60px,-260px) rotate(40deg) scale(.3)' }], { duration: 900, easing: 'ease-in', fill: 'forwards' }); bv.classList.add('dans'); await dur(900);
}

/* ===== bölümler ===== */
const DIZI = [[balon, liste, kosu, topla], [besle, kayip, kosu, hafiza], [hafiza, balon, kosu, topla], [kayip, besle, kosu, liste], [balon, topla, kosu, kayip]], DIZI2 = [[cumle, balon, kosu, cumleKur], [hafiza, cumle, topla, cumleKur], [cumle, kosu, kayip, cumleKur], [besle, cumle, liste, cumleKur], [cumle, topla, kosu, cumleKur]];      // oyunlar adadan adaya değişir
function adaOyna(i, st, tekrar) { oynat(async () => {
  const a = ADALAR[i], ks = a.k.map(k => k[0]), G = [ks.slice(0, 4), ks.slice(4, 7), ks.slice(7)], dz = cumleli(i) ? DIZI2[i % DIZI2.length] : DIZI[i % DIZI.length], du = DURAK(i); R = yeniR(); R.esk = eskiler(8, ks); sahneAc(a.renk, 'gun', du.length);
  alan.innerHTML = `<div class="sonuc"><h2>${a.ad}</h2><div class="bv">${bavi('dans', takim())}</div><p>10 kelime seni bekliyor</p></div>`; if (Kulak.VAR && S.mik === 1 && !susk) Kulak.yukle().catch(() => {}); await Promise.all([hazirla([...ks, ...R.esk], i), dur(1100)]); let hr = [];
  for (let s = Math.max(0, du.indexOf(st)); s < du.length; s++) {
    const k = du[s]; if (!tekrar) { S.cur = { ada: i, st: k }; kaydet(); } adim(s); R.gor = ks;
    if (k === 'k') { R.gor = []; if (R.esk.length > 3) await kopru(R.esk.slice(0, 5)); }
    else if (k[0] === 't') { const t = +k[1], es = ks.slice(0, [0, 4, 7][t]), yeni = G[t]; R.gor = [...es, ...yeni]; await tanis(yeni); await pekis(yeni); await dz[t](t ? kar([...yeni, ...kar(es).slice(0, 3)]) : dz[t] === hafiza || dz[t] === kayip || dz[t] === cumle ? kar(yeni) : [...kar(yeni), ...kar(yeni).slice(0, 2)]); }
    else if (k === 'o') await dz[3](dz[3] === hafiza || dz[3] === kayip ? kar(ks).sort((x, y) => (R.zayif[y] || 0) - (R.zayif[x] || 0)).slice(0, 6) : kar(ks).slice(0, 8));
    else if (k === 'e') await perde(kar(ks));
    else if (k === 'h') { const z = kar(ks).sort((x, y) => (x.length > 8) - (y.length > 8) || (R.zayif[y] || 0) - (R.zayif[x] || 0)); hr = z.slice(5); await tren(z.slice(0, 5)); }
    else { $('#arka').innerHTML = manzara(a.renk, 'firtina'); const l = kar([...ks, ...R.esk.slice(5)]); await duello(l, hr.length ? kar(hr) : kar(ks).slice(0, 5)); }
    ilerle(s, 1);
  }
  const d = ks.filter(w => R.ilk[w]).length, y = d === 10 ? 3 : d >= 7 ? 2 : 1, ilk = !S.lv[i];
  ks.forEach(w => { if (!S.w[w]) S.w[w] = { s: 1, d: bugun() + 1 }; else if (S.w[w].d <= bugun()) hatirla(w, R.ilk[w]); }); S.lv[i] = Math.max(y, S.lv[i] || 0); if (!tekrar) S.cur = null; const od = ilk ? 20 : 5; S.para += od; R.para += od; gunIsle(); gorevSay(0, 0, 1); kaydet(); if (ilk) await sandik();
  sonuc(ilk ? `${a.ad} kurtuldu!` : 'Aferin!', y, ks, y === 3 ? 'Düelloda on kelimenin onunu ilk seferde bildin.' : `Düelloda on kelimenin ${d} tanesini ilk seferde bildin.`, ilk && ADALAR[i + 1] ? `Sıradaki: ${ADALAR[i + 1].ad}` : '', () => adaOyna(i + 1));
}); }
function sonuc(b, y, ks, m, ileri, git) {
  $('#yol').innerHTML = ''; $('#kombo').className = 'rozet'; const bilmedi = ks.filter(w => R.ilk[w] === false);
  alan.innerHTML = `<div class="sonuc"><h2>${b}</h2>${y ? `<div class="yld">${[1, 2, 3].map(s => `<img src="i/_star.webp" alt="" class="${s > y ? 'yok' : ''}">`).join('')}</div>` : ''}<div class="bv">${bavi('dans', takim())}</div><p>${m}</p>${bilmedi.length ? `<p>Bunlara yarın yine bakacağız:</p><div class="sira2">${bilmedi.map(w => `<span>${res(w)}${w}</span>`).join('')}</div>` : ''}<div class="rozet" style="margin-top:6px">${res('_coin')}+${R.para}</div>${ileri ? `<button class="dgm" id="s1">${ileri}</button>` : ''}<button class="dgm beyaz" id="s2">Haritaya dön</button></div>`;
  fxs.bayram(); konfeti(); if (ileri) $('#s1').onclick = git; $('#s2').onclick = () => harita();
}
function savun() { oynat(async () => {
  const l = zamani().slice(0, 15); R = yeniR({ gor: l, savun: 1 }); sahneAc('#8c6bc0', 'firtina', 1); alan.innerHTML = `<div class="sonuc"><h2>Unutkan geri geldi!</h2><div class="bv" style="width:min(250px,60vw)">${unutkan('gul')}</div><p>${l.length} kelimeni çalmak istiyor. Hatırla, geri verme.</p></div>`; fxs.gul(); await Promise.all([hazirla(l), dur(1900)]);
  adim(0); const hz = [...l].sort((a, b) => S.w[b].s - S.w[a].s).filter(w => w.length < 9).slice(0, Math.min(4, l.length >> 1)); await duello(kar(l), kar(hz)); const a0 = ADALAR.map((_, i) => altinMi(i)); l.forEach(w => hatirla(w, R.ilk[w])); const ya = ADALAR.filter((_, i) => altinMi(i) && !a0[i]); S.sav = bugun(); S.para += 10 + ya.length * 50; R.para += 10 + ya.length * 50; gunIsle(); gorevSay(0, 0, 1); kaydet(); const d = l.filter(w => R.ilk[w]).length, n = biten();
  sonuc('Kelimelerini korudun!', 0, l, (d === l.length ? d === 1 ? 'Kelimen hâlâ aklındaydı.' : `${d} kelimenin hepsi hâlâ aklındaydı.` : `${l.length} kelimenin ${d} tanesi hâlâ aklındaydı.`) + (ya.length ? ` ${ya.map(a => a.ad).join(', ')} altına döndü!` : ''), n < ADALAR.length ? `Sıradaki: ${ADALAR[n].ad}` : '', () => adaOyna(n, S.cur && S.cur.ada === n ? S.cur.st : ''));
}); }
function yildirim() { const h = bilinen(); if (h.length < 8) return tost('Önce ilk adayı kurtar, sonra Yıldırım açılır'); oynat(async () => {
  const ag = new Set(kar([...new Set(h.map(w => W[w].ada))]).slice(0, 6)), h6 = h.filter(w => ag.has(W[w].ada)); R = yeniR({ gor: h6 }); sahneAc('#f0a03c', 'aksam', 1); alan.innerHTML = `<div class="sonuc"><h2>Yıldırım turu</h2><div class="bv">${res('now').replace('<img', '<img style="width:100%;height:auto"')}</div><p>60 saniyede kaç kelime hatırlarsın?</p><p>Rekorun: ${S.rekor}</p><button class="dgm" id="yb">Başla</button></div>`; const hz = hazirla(h6).catch(() => {}); await bekle(t => $('#yb').onclick = t); await Promise.race([hz, dur(5000)]); const hv = h6.filter(w => HAM[w]); if (hv.length < 8) throw { ag: 1 }; R.gor = hv;
  alan.innerHTML = '<p class="yonerge" style="font-size:30px;font-weight:800" id="ys">0</p><div class="sor hop"></div><div class="cv"></div>'; const sor = $('.sor', alan), cv = $('.cv', alan), son = performance.now() + 60000; let sk = 0, q = [], bitti = false; const don = dongu(() => { const k = son - performance.now(); ilerle(0, Math.max(0, k / 60000)); if (k <= 0) bitti = true; });
  while (!bitti) { if (!q.length) q = kar(hv); const w = q.pop(), t = Math.random() < .3 && S.ses;
    sor.innerHTML = t ? sesDgm + '<b class="uz">Duyduğun hangisi?</b>' : `${res(w)}<b class="${W[w].t.length > 11 ? 'uz' : ''}">${W[w].t}</b>`; if (t) { $('.ses', sor).onclick = () => soyle(w); soyle(w); }
    cv.innerHTML = `<div class="sec" style="margin:0">${kar([w, ...celdir(w, 3)]).map(o => `<button data-w="${o}">${t ? `${res(o)}${et(o)}` : o}</button>`).join('')}</div>`; let z;
    const b = await bekle(f => { $$('.sec button', cv).forEach(b => b.onclick = () => f(b)); z = setInterval(() => bitti && f(null), 120); }).finally(() => clearInterval(z)); if (!b) break; const ok = b.dataset.w === w; $$('.sec button', cv).forEach(x => { x.onclick = null; if (x.dataset.w === w) x.classList.add('dgr'); }); if (!ok) b.classList.add('yns');
    puan(w, ok); if (R.ilk[w] === undefined || !ok) R.ilk[w] = ok; if (ok) { sk += R.kombo >= 5 ? 2 : 1; const [x, y] = orta(b); sac(x, y, 10, 220); $('#ys').textContent = sk; if (!t) soyle(w); await dur(330); } else { S.w[w].d = Math.min(S.w[w].d, bugun() + 1); soyle(w); await dur(1300); } }
  don(); const rk = sk > S.rekor; if (rk) S.rekor = sk; gunIsle(); kaydet(); const g = Object.keys(R.ilk); sonuc(rk ? 'Yeni rekor!' : 'Süre doldu!', 0, g, `${sk} puan topladın. ${rk ? '' : `Rekorun ${S.rekor}.`}`, 'Bir daha', yildirim);
}); }

/* ===== günün görevleri ===== */
const GOREV = [['30 kelime hatırla', 30, 'n'], ['Üst üste 12 doğru yap', 12, 'k'], ['Bir ada kurtar ya da kelimelerini koru', 1, 't']];
const gv = () => { if (!S.gv || S.gv.g !== bugun()) S.gv = { g: bugun(), n: 0, k: 0, t: 0, b: 0, al: [0, 0, 0], sn: 0 }; return S.gv; };
function gorevSay(n, k, t) { const g = gv(); g.n += n; g.k = Math.max(g.k, k); g.t += t; GOREV.forEach(([ad, h, a], i) => { if (g[a] >= h && !g.al[i]) { g.al[i] = 1; S.para += 15; if (R) R.para += 15; tost('Günün görevi tamam! +15 altın'); fxs.para(); } }); }
function gorevler() {
  const g = gv(), b = g.al.reduce((x, y) => x + y, 0); pencere('Günün görevleri', `<p>Her gün yenilenir. Üçünü de bitirince günün sandığı açılır.</p>${GOREV.map(([ad, h, a], i) => `<div class="grv ${g.al[i] ? 'ok' : ''}"><div><b>${ad}</b><div class="cub"><i style="width:${Math.min(100, g[a] / h * 100)}%"></i></div></div><span>${g.al[i] ? 'Tamam' : `${Math.min(g[a], h)} / ${h}`}</span></div>`).join('')}<button class="kutu2" id="gs" ${b === 3 && !g.sn ? '' : 'disabled'}><img src="i/_gift.webp" alt="">${g.sn ? 'Bugünün sandığı açıldı, yarın yenisi gelecek' : b === 3 ? 'Sandığı aç!' : `Günün sandığı için ${3 - b} görev kaldı`}</button>`);
  $('#gs').onclick = e => { const al = 50 + (Math.random() * 6 | 0) * 10, [x, y] = orta(e.currentTarget); g.sn = 1; S.para += al; kaydet(); fxs.bayram(); sac(x, y, 40, 480); konfeti(); gorevler(); tost(`Sandıktan ${al} altın çıktı`); };
}

/* ===== altın ada: on kelimesi de iyice oturmuş ada ===== */
const altinMi = i => ADALAR[i].k.every(k => S.w[k[0]] && S.w[k[0]].s >= 5);

/* ===== haritada Bavi'ye dokun: ayaküstü bir kelime ===== */
function baviSor() {
  const e = $('#bavS'); if (e) return e.remove(); const h = kar(bilinen().filter(w => HAM[w])); if (h.length < 6) { fxs.ham(); return tost('Önce bir ada kurtaralım, sonra sana kelime sorarım'); }
  const w = h.slice(0, 8).sort((a, b) => S.w[a].s - S.w[b].s)[0], bh = $('#bavH'), g = $('#dunya').clientWidth, k = document.createElement('div'); R = R || yeniR(); R.gor = h; const ops = kar([w, ...celdir(w, 2)]);
  k.id = 'bavS'; k.className = 'hop'; k.style.top = bh.offsetTop + 122 + 'px'; k.style.left = Math.max(10, Math.min(g - 260, bh.offsetLeft - 76)) + 'px'; k.innerHTML = `<p>${res(w)}<span>Bunun İngilizcesi neydi?<b>${W[w].t}</b></span></p><div>${ops.map(o => `<button data-w="${o}">${o}</button>`).join('')}</div>`; $('#dunya').append(k); k.scrollIntoView({ block: 'nearest', behavior: RM ? 'auto' : 'smooth' }); fxs.ham(); oyna(k, [{ transform: 'scale(.6)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 200 });
  $$('button', k).forEach(b => b.onclick = () => { $$('button', k).forEach(x => { x.onclick = null; if (x.dataset.w === w) x.classList.add('dgr'); }); const ok = b.dataset.w === w, v = gv(); soyle(w); if (ok) { fxs.dogru(3); const [x, y] = orta(b); sac(x, y, 16, 260); if (v.b < 10) { v.b++; S.para++; } gorevSay(1, 0, 0); $('.bavi', bh).classList.add('dans'); } else { b.classList.add('yns'); fxs.yanlis(); S.w[w].d = Math.min(S.w[w].d, bugun() + 1); } kaydet(); hud(); setTimeout(() => { k.remove(); $('#bavH .bavi')?.classList.remove('dans'); }, ok ? 1100 : 2000); });
}

/* ===== son düello: Unutkan'ın kalesi ===== */
function kale() { oynat(async () => {
  const l = kar(kar(bilinen()).sort((a, b) => S.w[a].s - S.w[b].s).slice(0, 60)).slice(0, 24); R = yeniR({ gor: l }); sahneAc('#6a4fa3', 'firtina', 1);
  alan.innerHTML = `<div class="sonuc"><h2>Unutkan'ın kalesi</h2><img class="cks" src="i/_kale.webp" alt=""><p>Son düello! Bütün denizlerden 24 kelime. Hazır mısın?</p><button class="dgm" id="kb">Kaleye gir</button></div>`; const hz = hazirla(l); hz.catch(() => {}); await bekle(t => $('#kb').onclick = t); await hz;
  adim(0); await duello(l, kar(l.filter(w => w.length < 8)).slice(0, 8)); S.final = bugun(); S.para += 200; gunIsle(); kaydet(); diploma();
}); }
function diploma() {
  if ($('#sahne').hidden) { durdur(); sahneAc('#f0a03c', 'aksam', 0); } $('#yol').innerHTML = ''; $('#kombo').className = 'rozet'; fxs.bayram(); konfeti(); setTimeout(konfeti, 1200);
  alan.innerHTML = `<div class="sonuc"><div class="dip hop"><p>Kelime Ustası Belgesi</p><h2>${TOPLAM} kelime</h2><p>${ADALAR.length} ada kurtarıldı, Unutkan'ın kalesi düştü.</p><div class="dik"><div>${bavi('', takim())}</div><div>${unutkan('dost')}</div></div><p>Unutkan artık kimseden kelime çalmıyor, Bavi'nin en iyi dostu oldu.</p><small>${new Date(S.final * 864e5).toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' })}</small></div><button class="dgm" id="s2">Haritaya dön</button></div>`; $('#s2').onclick = () => harita();
}

/* ===== yedek kodu: her kelime için güç ve gün (4 harf), adaların yıldızları ve ötekiler ===== */
const PSIRA = [...ADALAR].sort((a, b) => a.p - b.p), SIRA = PSIRA.flatMap(a => a.k.map(k => k[0]));
function yedekAl() { const k = SIRA.map(w => S.w[w] ? S.w[w].s + (S.w[w].d - 20000).toString(36).padStart(3, '0') : '-').join(''), { w, lv, ...o } = S; return 'BAVI1.' + btoa(unescape(encodeURIComponent(JSON.stringify([k, PSIRA.map(a => lv[ADALAR.indexOf(a)] || 0).join(''), o])))); }
function yedekYukle(m) { const [k, lv, o] = JSON.parse(decodeURIComponent(escape(atob(m.trim().replace(/^BAVI1\./, '').replace(/\s/g, ''))))), w = {}; let p = 0; for (const x of SIRA) { if (p >= k.length) break; if (k[p] === '-') { p++; continue; } w[x] = { s: +k[p], d: parseInt(k.slice(p + 1, p + 4), 36) + 20000 }; if (!(w[x].s >= 0 && w[x].s < 7) || !(w[x].d > 0)) throw 0; p += 4; } const l = {}; [...lv].forEach((y, i) => { if (+y) l[ADALAR.indexOf(PSIRA[i])] = +y; }); if (o.v !== 2) { if (o.cur && o.cur.ada >= 20) o.cur.ada += 8; o.v = 2; } S = { ...BOS, ...o, w, lv: l }; durakCevir(); kaydet(); }

/* ===== ayarlar ===== */
let kurulum = null; addEventListener('beforeinstallprompt', e => { e.preventDefault(); kurulum = e; });
const SITE = /github\.io$|^127\.0\.0\.1$|^localhost$/.test(location.hostname) && 'serviceWorker' in navigator;
function ayarlar() {
  pencere('Ayarlar', `<button class="dgm beyaz ay" id="y1">${S.ses ? SES_SVG : SESSIZ_SVG}Ses: ${S.ses ? 'açık' : 'kapalı'}</button>${Kulak.VAR ? `<button class="dgm beyaz ay" id="y7">${MIK_SVG}Mikrofon: ${S.mik === 0 || susk ? 'kapalı' : 'açık'}</button><p>Bavi söylediğin kelimeyi dinler, doğru mu diye bakar. Sesin bu cihazdan çıkmaz, kaydedilmez.</p>` : ''}${kurulum ? '<button class="dgm ay" id="y6">Telefona uygulama olarak kur</button>' : ''}${SITE ? '<button class="dgm beyaz ay" id="y5">İnternetsiz oynamak için hepsini indir</button><p id="ind">Yaklaşık ' + (Kulak.VAR ? 26 : 18) + ' MB. İndikten sonra uçak modunda da oynanır.</p>' : ''}
  <h3>İlerlemeni yedekle</h3><p>İlerlemen yalnız bu cihazda durur. Telefon değişirse ya da tarayıcı temizlenirse kaybolmasın diye kodu kopyala, kendine WhatsApp'tan gönder.</p><button class="dgm beyaz ay" id="y2">Yedek kodunu kopyala</button><textarea id="yk" rows="3" placeholder="Yedek kodunu buraya yapıştır" aria-label="Yedek kodu"></textarea><button class="dgm beyaz ay" id="y3">Yedeği geri yükle</button>
  <h3>Baştan başla</h3><p>Bütün kelimeler, altınlar ve çıkartmalar silinir.</p><button class="dgm beyaz ay" id="y4">Her şeyi sil</button>
  <h3>Kaynaklar</h3><p class="kyn">Kelimelerin bir bölümü New General Service List - Spoken 1.2 (Browne ve Culligan, CC BY-SA 4.0) ve SUBTLEX-US sıklık listelerinden seçildi. Resimler Microsoft Fluent Emoji (MIT), yazı tipi Baloo 2 (OFL 1.1), sesler Kokoro ses motoru (Apache 2.0), dinleme sherpa-onnx küçük zipformer modeli (Apache 2.0) ve ONNX Runtime (MIT). Hesap istenmez, hiçbir bilgi toplanmaz.</p>`);
  if ($('#y7')) $('#y7').onclick = () => { if (S.mik === 0 || susk) { susk = false; if (S.mik === 0) S.mik = 1; } else S.mik = 0; kaydet(); ayarlar(); };
  $('#y1').onclick = () => { S.ses = !S.ses; kaydet(); ayarlar(); if (S.ses) ton(700); };
  $('#y2').onclick = async () => { const k = yedekAl(); try { await navigator.clipboard.writeText(k); tost('Kod kopyalandı. Şimdi bir yere yapıştırıp sakla.'); } catch (e) { const t = $('#yk'); t.value = k; t.focus(); t.select(); tost('Kod kutuya yazıldı. Basılı tutup kopyala.'); } };
  $('#y3').onclick = () => { const m = $('#yk').value; if (!m.trim()) return tost('Önce kodu kutuya yapıştır'); try { yedekYukle(m); $('#pen').hidden = true; harita(); tost('Yedek yüklendi'); } catch (e) { tost('Bu kod okunamadı. Baştan sona eksiksiz yapıştır.'); } };
  let em = 0; $('#y4').onclick = e => { if (!em++) { e.currentTarget.textContent = 'Emin misin? Silmek için bir daha dokun'; return; } S = { ...BOS, w: {}, lv: {}, mallar: [], cik: [] }; kaydet(); $('#pen').hidden = true; harita(); acilis(); };
  if ($('#y6')) $('#y6').onclick = () => { kurulum.prompt(); kurulum = null; ayarlar(); };
  if ($('#y5')) $('#y5').onclick = async e => { const b = e.currentTarget, u = [...ADALAR.map(a => `p/a${a.p}.json`), ...ADALAR.filter(a => a.k[0][3]).map(a => `p/b${a.p}.json`), 'p/c.json', 'p/c2.json', ...(Kulak.VAR ? Kulak.DOSYA : [])]; b.disabled = true; let n = 0, k = 0; for (const x of u) { try { const r = await fetch(x); if (!r.ok) throw 0; await r.arrayBuffer(); n++; } catch (h) { k++; } if ($('#ind')) $('#ind').textContent = `İndiriliyor: ${n} / ${u.length}`; } b.disabled = false; if ($('#ind')) $('#ind').textContent = k ? `${k} parça inemedi. İnterneti denetleyip yeniden dokun.` : 'Hepsi indi. Artık internetsiz de oynanır.'; };
}

/* ===== pencereler ===== */
const kelimeler = l => `<div class="kel">${l.map(w => `<button data-w="${w}">${res(w)}${w}<small>${W[w].t}</small><span class="guc" title="Hafızandaki gücü">${[1, 2, 3, 4, 5].map(i => `<i class="${S.w[w] && S.w[w].s >= i ? 'v' : ''}"></i>`).join('')}</span></button>`).join('')}</div>`;
function kelBagla(k) { $$('.kel button', k).forEach(e => { e.onclick = () => soyle(e.dataset.w); if (!HAM[e.dataset.w]) paket(W[e.dataset.w].ada).catch(() => {}); }); }
function pencere(b, h) { $('#penb').textContent = b; $('#penic').innerHTML = h; $('#pen').hidden = false; $('#penic').scrollTop = 0; kelBagla($('#penic')); }
$('#penk').onclick = () => { $('#pen').hidden = true; haritaCiz(); acilis(); };
$('#bCanta').onclick = () => {
  const b = bilinen(), g5 = b.filter(w => S.w[w].s >= 5).length; pencere('Bavulum', b.length ? `<p>${b.length} kelime kurtarıldı, ${g5} tanesi iyice oturdu. On kelimesi de oturan ada haritada altına döner. Adaya dokun, kelimelerini gör. Yeşil çizgiler kelimenin hafızandaki gücünü gösterir.</p>` + ADALAR.map((a, i) => { const l = a.k.map(k => k[0]).filter(w => S.w[w]), o = l.reduce((t, w) => t + Math.min(5, S.w[w].s), 0) / Math.max(1, l.length); return l.length ? `<details data-i="${i}"><summary><img src="i/${a.ik}.webp" alt=""><b>${a.ad}</b><span class="guc">${[1, 2, 3, 4, 5].map(k => `<i class="${o >= k - .5 ? 'v' : ''}"></i>`).join('')}</span></summary></details>` : ''; }).join('') : `<div class="vitrin">${bavi('ac', takim())}</div><p style="text-align:center">Bavulun boş. İlk adayı kurtarınca kelimelerin burada birikecek.</p>`);
  $$('#penic details').forEach(e => e.ontoggle = () => { if (!e.open || $('.kel', e)) return; const i = +e.dataset.i; e.insertAdjacentHTML('beforeend', kelimeler(ADALAR[i].k.map(k => k[0]).filter(w => S.w[w]))); kelBagla(e); });
};
$('#bYil').onclick = yildirim;
const MAL = [['sapka', 'h6', 'Kurdele', 30], ['sapka', 'h3', 'Kep', 40], ['sapka', 'h4', 'Hasır şapka', 60], ['gozluk', 'g2', 'Dalgıç gözlüğü', 80], ['gozluk', 'g1', 'Güneş gözlüğü', 100], ['sapka', 'h1', 'Silindir şapka', 120], ['sapka', 'h5', 'Mezuniyet kepi', 160], ['sapka', 'h2', 'Taç', 300], ['renk', 'mavi', 'Deniz mavisi', 50], ['renk', 'nane', 'Nane yeşili', 50], ['renk', 'mor', 'Mor', 50], ['renk', 'altin', 'Altın', 400]], RK = { mavi: '#2f86e6', nane: '#2fb57f', mor: '#8c5be0', altin: '#f7bd25' };
function sus() {
  pencere("Bavi'yi süsle", `<div class="vitrin">${bavi('', takim())}</div><p style="text-align:center">Doğru bildikçe altın kazanırsın. Şu an ${S.para} altının var.</p><div class="mal">${MAL.map(([y, k, a, f], i) => { const v = S.mallar.includes(k), t = S[y] === k; return `<button data-i="${i}" class="${t ? 'sec1' : ''}">${y === 'renk' ? `<div class="rk" style="background:${RK[k]}"></div>` : `<img class="b" src="i/${k}.webp" alt="">`}${a}<span>${v ? (t ? 'Çıkar' : 'Tak') : `${res('_coin')}${f}`}</span></button>`; }).join('')}</div><h3>Çıkartma albümü, ${S.cik.length} / ${Object.keys(CIK).length}</h3><p>Her kurtardığın adanın sandığından bir tane çıkar.</p><div class="album">${Object.keys(CIK).map(k => `<div class="${S.cik.includes(k) ? '' : 'yok'}"><img ${RES[k] ? `src="${RES[k]}"` : `data-w="${k}"`} alt="">${S.cik.includes(k) ? CIK[k] : '?'}</div>`).join('')}</div>`); paket('c').catch(() => {});
  $$('.mal button').forEach(e => e.onclick = () => { const [y, k, , f] = MAL[e.dataset.i], p = $('#penic').scrollTop; if (!S.mallar.includes(k)) { if (S.para < f) return tost(`${f - S.para} altın daha lazım`); S.para -= f; S.mallar.push(k); S[y] = k; fxs.para(); const [a, b] = orta(e); sac(a, b, 18, 240); } else S[y] = S[y] === k ? '' : k; kaydet(); sus(); $('#penic').scrollTop = p; });
}
$('#bSap').onclick = sus;

/* ===== açılış hikâyesi ===== */
function hikaye() {
  const H = [[unutkan('gul'), 'Bu Unutkan', `Huysuz bir bulut. ${ADALAR.length} adaya sis çöktürdü, ${TOPLAM} İngilizce kelimeyi çuvalına doldurup kaçtı.`, 'Eyvah, sonra?'], [bavi('ac', takim()), 'Bu da Bavi', 'Canlı bir bavul. Hatırladığın kelimeleri yer, içinde saklar. Tek başına yapamaz, sana ihtiyacı var.', 'Ben varım'], [unutkan(), 'Bir de uyarı', 'Unutkan inatçıdır. Öğrendiğin kelimeleri birkaç gün sonra yine çalmaya gelir. Hatırlarsan eli boş döner.', 'Maceraya başla']]; let i = 0; const h = $('#hik'); h.hidden = false;
  const ciz = () => { const [r, b, m, d] = H[i]; h.innerHTML = `<div class="r"><div>${r}</div></div><h2>${b}</h2><p>${m}</p><button class="dgm">${d}</button>`; if (i !== 1) fxs.gul(); $('button', h).onclick = () => { if (++i < H.length) ciz(); else { h.hidden = true; S.hik = 1; kaydet(); adaOyna(0); } }; }; ciz();
}

/* ===== başlat ===== */
$('#cik').onclick = () => { harita(); if (S.cur) tost(kayitVar ? 'Kaldığın durak saklandı' : 'Bu tarayıcı ilerlemeyi saklamıyor'); };
let boyZ; addEventListener('resize', () => { boy(); clearTimeout(boyZ); boyZ = setTimeout(() => { if (!$('#harita').hidden) { haritaCiz(); acilis(); } }, 150); });
addEventListener('visibilitychange', () => { if (document.hidden) Kulak.kapat(); });
addEventListener('visibilitychange', () => { if (!document.hidden && !$('#harita').hidden) { haritaCiz(); acilis(); } });
$('#unuK').innerHTML = unutkan(); boy();
let basladi = false;
function basla(d) { if (basladi) return; basladi = true; if (d && d.S && !bilinen().length && !S.cur) { S = { ...BOS, ...goc(d.S) }; durakCevir(); } haritaCiz(); kaydirAda(); setTimeout(onYukle, 600); acilis(); }
function acilis() { if (S.hik) return; const a = $('#ana'); a.className = 'dgm'; a.innerHTML = `Başla<small>${TOPLAM} kelimeyi geri al</small>`; a.onclick = hikaye; }
$('#kalan').onclick = savun;
const hot = window.claude && window.claude.hot; if (hot && hot.snapshot) hot.snapshot(() => ({ S }));
if (SITE) addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
if (hot && hot.ready) { hot.ready(basla); setTimeout(basla, 1200); } else basla();
}
