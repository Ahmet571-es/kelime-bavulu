'use strict';
/* Elle çizilen karakterler ve arka planlar (SVG metni döndürür). */

let SVGNO = 0;

/* Bavi: canlı bavul. sinif: ac (ağzı açık), ye (çiğniyor), dans */
function bavi(sinif = '', takim = {}) {
  const n = ++SVGNO, r = { mavi: ['#7cc0ff', '#2f86e6', '#1b5bb0'], nane: ['#8fe8bd', '#2fb57f', '#1a8059'], mor: ['#c7a4ff', '#8c5be0', '#5f37a8'], altin: ['#ffe889', '#f7bd25', '#c08506'] }[takim.renk] || ['#ff8f70', '#f8583c', '#cf3a26'];
  const [a, b, c] = r;
  return `<svg class="bavi ${sinif}" viewBox="0 -46 220 286" aria-hidden="true">
  <defs><linearGradient id="bv${n}" x1="0" y1="0" x2=".5" y2="1"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>
  <clipPath id="bg${n}"><rect x="24" y="112" width="172" height="98" rx="26"/></clipPath><clipPath id="bk${n}"><rect x="24" y="42" width="172" height="80" rx="28"/></clipPath></defs>
  <ellipse cx="110" cy="230" rx="82" ry="9" fill="#2c1f45" opacity=".2"/>
  <path d="M76 200v22M144 200v22" stroke="#7a3b22" stroke-width="15" stroke-linecap="round"/><path d="M60 228c0-9 8-13 18-13s14 6 14 13zM128 228c0-9 5-13 15-13s18 6 18 13z" fill="#2c1f45"/>
  <path d="M30 150c-18 2-26 14-22 30M190 150c18 2 26 14 22 30" stroke="${c}" stroke-width="13" stroke-linecap="round" fill="none"/><circle cx="8" cy="182" r="10" fill="#ffe1c4"/><circle cx="212" cy="182" r="10" fill="#ffe1c4"/>
  <rect x="34" y="66" width="152" height="80" rx="20" fill="#5a1026"/><path d="M62 146c6-26 90-26 96 0z" fill="#ff7f96"/>
  <rect x="24" y="112" width="172" height="98" rx="26" fill="url(#bv${n})"/>
  <g clip-path="url(#bg${n})"><path d="M160 100h50v120H40c70 0 120-40 120-120z" fill="${c}" opacity=".5"/><rect x="24" y="112" width="172" height="8" fill="#fff" opacity=".28"/>
   <rect x="50" y="108" width="17" height="110" fill="#ffd043"/><rect x="153" y="108" width="17" height="110" fill="#e6ae22"/>
   <path d="M20 178l34 36H20zM200 178l-34 36h34z" fill="#8a4a2b"/></g>
  ${(takim.cik || []).map((u, i) => `<g transform="rotate(${[-8, 9, -3][i]} ${[86, 134, 110][i]} ${[158, 156, 186][i]})"><circle cx="${[86, 134, 110][i]}" cy="${[158, 156, 186][i]}" r="19" fill="#fff"/><image href="${u}" x="${[86, 134, 110][i] - 15}" y="${[158, 156, 186][i] - 15}" width="30" height="30"/></g>`).join('')}
  <rect x="96" y="112" width="28" height="24" rx="6" fill="#ffd043"/><rect x="96" y="128" width="28" height="8" rx="4" fill="#d99a12"/><circle cx="110" cy="122" r="4" fill="#7a3b22"/>
  <g class="kapak" style="transform-origin:110px 118px">
   <path d="M82 46c0-26 8-34 28-34s28 8 28 34" fill="none" stroke="#7a3b22" stroke-width="12" stroke-linecap="round"/>
   <rect x="24" y="42" width="172" height="80" rx="28" fill="url(#bv${n})"/>
   <g clip-path="url(#bk${n})"><path d="M172 30h40v100h-70c22-20 34-60 30-100z" fill="${c}" opacity=".45"/><rect x="50" y="36" width="17" height="90" fill="#ffd043"/><rect x="153" y="36" width="17" height="90" fill="#e6ae22"/><path d="M34 60c6-9 16-11 34-11h50" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".45" fill="none"/></g>
   <path d="M78 121h16v7c0 5-3 8-8 8s-8-3-8-8zM126 121h16v7c0 5-3 8-8 8s-8-3-8-8z" fill="#fff"/>
   <g class="goz"><circle cx="82" cy="84" r="21" fill="#fff"/><circle cx="138" cy="84" r="21" fill="#fff"/><circle cx="86" cy="87" r="12" fill="#2c1f45"/><circle cx="134" cy="87" r="12" fill="#2c1f45"/><circle cx="90" cy="82" r="4.5" fill="#fff"/><circle cx="138" cy="82" r="4.5" fill="#fff"/></g>
   <ellipse cx="54" cy="106" rx="10" ry="6" fill="#ff9fb0" opacity=".9"/><ellipse cx="166" cy="106" rx="10" ry="6" fill="#ff9fb0" opacity=".9"/>
   ${takim.gozluk ? `<image href="i/${takim.gozluk}.webp" x="50" y="${takim.gozluk === 'g1' ? 26 : 24}" width="120" height="120"/>` : ''}
   ${takim.sapka ? `<image href="i/${takim.sapka}.webp" x="58" y="${takim.sapka === 'h6' ? -34 : -44}" width="104" height="104"/>` : ''}
  </g></svg>`;
}

/* Unutkan: kelime çalan huysuz bulut */
function unutkan(sinif = '') {
  const n = ++SVGNO;
  return `<svg class="unut ${sinif}" viewBox="0 0 250 190" aria-hidden="true">
  <defs><linearGradient id="un${n}" x2="0" y2="1"><stop stop-color="#a883dd"/><stop offset="1" stop-color="#6a47a8"/></linearGradient></defs>
  <g class="kolu"><path d="M48 116c-20 4-30 16-32 32" stroke="#5b3f8f" stroke-width="12" stroke-linecap="round" fill="none"/><path d="M2 148c-4 22 6 34 20 34s26-12 20-34c-4-7-8-9-9-16H12c-1 7-6 9-10 16z" fill="#f2c98a"/><path d="M12 133h21" stroke="#a8693a" stroke-width="5" stroke-linecap="round"/><path d="M14 158c0-8 16-8 16 0 0 6-8 5-8 11M22 175v.5" stroke="#8a4a2b" stroke-width="4" stroke-linecap="round" fill="none"/></g>
  <path fill="url(#un${n})" d="M66 156c-28 0-44-18-42-40 2-20 18-31 34-31 0-30 24-51 52-51 14 0 26 5 35 14 34-8 60 14 60 42 22 2 35 16 35 34 0 20-16 32-38 32z"/>
  <path fill="#4c3280" opacity=".55" d="M66 156c-28 0-44-18-42-38 14 18 40 22 70 18 40-6 90 8 146-16-1 22-17 36-38 36z"/>
  <path d="M76 72c4-14 18-24 34-24" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".4" fill="none"/>
  <circle cx="104" cy="96" r="17" fill="#fffbe0"/><circle cx="160" cy="96" r="17" fill="#fffbe0"/><circle cx="101" cy="100" r="8" fill="#2c1f45"/><circle cx="156" cy="100" r="8" fill="#2c1f45"/>
  <path class="kas" d="M82 78l38 12M182 78l-38 12" stroke="#33205e" stroke-width="10" stroke-linecap="round"/>
  <path class="agiz1" d="M112 134c12-11 28-11 40 0" stroke="#33205e" stroke-width="7" stroke-linecap="round" fill="none"/>
  <path class="agiz2" d="M108 122h48c0 18-10 26-24 26s-24-8-24-26z" fill="#33205e"/><path class="agiz2" d="M120 143c4-7 20-7 24 0-3 4-7 5-12 5s-9-1-12-5z" fill="#ff7f96"/>
  <path d="M206 34c0-11 20-11 20 1 0 8-10 7-10 16M216 63v.5" stroke="#5b3f8f" stroke-width="7" stroke-linecap="round" fill="none" opacity=".8"/></svg>`;
}

/* Sis: kilitli adanın üstünü örten bulut */
const sis = `<svg class="sis" viewBox="0 0 160 84" aria-hidden="true"><path fill="#7d61ad" opacity=".82" d="M34 74C14 74 6 62 8 50c2-11 12-17 22-17 2-18 18-28 34-26 8 1 14 4 19 9 20-6 40 6 42 24 14 0 24 8 24 19 0 10-9 15-20 15z"/><path fill="#9b80c9" opacity=".7" d="M28 44c4-18 18-30 34-28 6 0 11 2 15 6-22-1-36 8-49 22z"/><path d="M68 40v-5a10 10 0 0 1 20 0v5" stroke="#fff5df" stroke-width="5" fill="none"/><rect x="62" y="39" width="32" height="24" rx="7" fill="#fff5df"/><circle cx="78" cy="51" r="4" fill="#5b3f8f"/></svg>`;

/* Haritadaki ada */
const kara = renk => `<svg class="kara" viewBox="0 0 168 96" aria-hidden="true"><ellipse cx="84" cy="66" rx="82" ry="27" fill="#fff" opacity=".28"/><path d="M12 58c8-22 40-28 72-28s64 6 72 28c2 18-34 30-72 30S10 76 12 58z" fill="#d9b36a"/><path d="M12 54c8-22 40-28 72-28s64 6 72 28c2 17-34 26-72 26S10 71 12 54z" fill="#fbe3a9"/><path d="M26 47c10-17 36-22 58-22s48 5 58 22c-3 13-30 18-58 18S29 60 26 47z" fill="${renk}"/><path d="M34 40c12-9 30-13 50-13s34 3 46 10c-26-5-62-6-96 3z" fill="#fff" opacity=".3"/><path d="M26 47c6 8 28 11 58 11s52-3 58-11c-3 13-30 18-58 18S29 60 26 47z" fill="#2c1f45" opacity=".13"/></svg>`;

/* Oyun arka planı: gökyüzü, tepeler, adanın kendi rengi */
function manzara(renk, tur) {
  const n = ++SVGNO, g = { gun: ['#8fdcf2', '#e4f7ee'], aksam: ['#ffb36b', '#ffe9b5'], firtina: ['#b69be0', '#f3c9a8'] }[tur] || ['#8fdcf2', '#e4f7ee'];
  const gunes = tur === 'firtina' ? '' : `<circle cx="318" cy="150" r="64" fill="#fff" opacity=".35"/><circle cx="318" cy="150" r="44" fill="#fff8d6"/>`;
  return `<svg viewBox="0 0 400 800" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="mz${n}" x2="0" y2="1"><stop stop-color="${g[0]}"/><stop offset=".8" stop-color="${g[1]}"/></linearGradient></defs>
  <rect x="-600" width="1600" height="800" fill="url(#mz${n})"/>${gunes}
  <path fill="#fff" opacity=".7" d="M40 214c-16 0-20-18-6-23 1-16 22-21 30-8 12-6 26 2 24 14 14 2 12 17-1 17zM236 306c-12 0-15-14-4-17 1-12 17-16 23-6 9-5 20 1 18 10 11 2 9 13-1 13z"/>
  <path fill="${renk}" opacity=".38" d="M-600 640c200-70 360-60 520-10s160-60 270-62 130 74 250 40 330-60 560 20v200h-1600z"/>
  <path fill="${renk}" opacity=".7" d="M-600 700c260-60 440-40 600-14s220-38 370-20 390-20 630 30v120h-1600z"/>
  <path fill="${renk}" d="M-600 752c300-40 560-34 760-14 160-26 500-26 840 10v60h-1600z"/><path fill="#2c1f45" opacity=".1" d="M-600 776c300-24 560-20 760-6 160-18 500-18 840 6v40h-1600z"/></svg>`;
}

const BRENK = [['#ff8f7d', '#ee4438', '#b72220'], ['#7fc4ff', '#2b84ea', '#1758aa'], ['#8be4a0', '#2fae58', '#177a39'], ['#ffc877', '#f58a16', '#bd5c00'], ['#d0b0ff', '#8d5be2', '#5f36a8'], ['#ffaed0', '#ea4f93', '#ad2a66']];
function balonSVG(i) {
  const n = ++SVGNO, [a, b, c] = BRENK[i % BRENK.length];
  return `<svg viewBox="0 0 108 142" aria-hidden="true"><defs><radialGradient id="bl${n}" cx=".34" cy=".26" r=".85"><stop stop-color="${a}"/><stop offset=".6" stop-color="${b}"/><stop offset="1" stop-color="${c}"/></radialGradient></defs><path d="M54 112c-6 10 8 14 0 28" stroke="#2c1f45" stroke-width="2.5" fill="none" opacity=".5"/><path fill="url(#bl${n})" d="M54 4c30 0 49 21 49 50 0 28-24 50-43 55l5 8H43l5-8C29 104 5 82 5 54 5 25 24 4 54 4z"/><path d="M22 44c2-14 10-22 20-26" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".6" fill="none"/></svg>`;
}
const kartSirt = `<svg class="srt" viewBox="0 0 100 120" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path fill="#6f50a8" d="M0 84c20-16 34-6 50-14s30-18 50-8v58H0z"/><path d="M36 50c0-20 30-20 30 0 0 13-15 12-15 25M51 90v.5" stroke="#fff5df" stroke-width="9" stroke-linecap="round" fill="none" opacity=".85"/></svg>`;
const lokomotif = renk => `<svg class="loko" viewBox="0 0 84 78" aria-hidden="true"><path d="M12 8h12l3 18H9z" fill="#3a2c55"/><rect x="6" y="4" width="24" height="8" rx="4" fill="#ffd043"/><rect x="4" y="26" width="50" height="34" rx="12" fill="${renk}"/><rect x="42" y="6" width="38" height="54" rx="8" fill="${renk}"/><rect x="50" y="15" width="22" height="19" rx="5" fill="#dff5ff"/><rect x="4" y="46" width="76" height="14" rx="6" fill="#2c1f45" opacity=".2"/><circle cx="13" cy="42" r="5" fill="#ffd043"/><circle cx="20" cy="64" r="12" fill="#3a2c55"/><circle cx="20" cy="64" r="5" fill="#8f7bb0"/><circle cx="62" cy="64" r="12" fill="#3a2c55"/><circle cx="62" cy="64" r="5" fill="#8f7bb0"/></svg>`;
const SES_SVG = '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12v8h5l7 6V6l-7 6z" fill="currentColor"/><path d="M21.500 12c2 2 2 6 0 8M25 8.500c4 4 4 11 0 15"/></svg>';
const SESSIZ_SVG = '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12v8h5l7 6V6l-7 6z" fill="currentColor"/><path d="M22 13l7 7M29 13l-7 7"/></svg>';
const kopruSVG = `<svg viewBox="0 0 400 150" preserveAspectRatio="none" aria-hidden="true"><path d="M0 92h84c6 14-6 26 0 42 3 8-2 12-4 16H0zM400 92h-84c-6 14 6 26 0 42-3 8 2 12 4 16h80z" fill="#b07a48"/><path d="M0 84h88c4 0 5 14-2 15-18 3-30-4-48 1S8 98 0 102zM400 84h-88c-4 0-5 14 2 15 18 3 30-4 48 1s30-2 38 2z" fill="#69b85c"/><path d="M84 132c40-8 60 8 116 0s80 6 116-2v20H84z" fill="#35a9d6"/><path d="M84 92Q200 118 316 92" stroke="#7a4a26" stroke-width="3" fill="none"/></svg>`;
