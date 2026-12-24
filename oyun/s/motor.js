'use strict';
/* Söylenen kelimeyi cihazın içinde dinleyen işçi. Ses hiçbir yere gönderilmez.
   Model: sherpa-onnx-kws-zipformer-gigaspeech-3.3M (Apache 2.0). Puan = kelimenin bütün hizalamalarının log olasılığı (transducer). */
let KD, BR, EN, P, ES, T, KEL, girdi, dekO;
const N = 45, ATLA = 32, onb = new Map();
const f32 = (v, d) => new ort.Tensor('float32', v, d);
async function kur(m) {
  ort.env.wasm.numThreads = 1; ort.env.wasm.proxy = false; ort.env.wasm.wasmPaths = { 'ort-wasm-simd.wasm': m.wasm, 'ort-wasm.wasm': m.wasm }; ort.env.logLevel = 'error';
  const o = { executionProviders: ['wasm'], graphOptimizationLevel: 'all' }; EN = await ort.InferenceSession.create(m.dinle, o); KD = await ort.InferenceSession.create(m.kod, o); BR = await ort.InferenceSession.create(m.birles, o);
  P = m.parca.p; ES = m.parca.e; T = m.parca.t; KEL = Object.keys(P); girdi = m.boyut; dekO = KD.outputNames[0]; await bak(new Float32Array(16000), 'cat', [], 0);      // ısınma
}
/* kaldi uyumlu 80 bantlı fbank */
const PEN = 512, W0 = new Float32Array(400).map((_, i) => Math.pow(.5 - .5 * Math.cos(2 * Math.PI * i / 399), .85));
const MEL = (() => { const mel = f => 1127 * Math.log(1 + f / 700), a = mel(20), b = mel(7600), d = (b - a) / 81, R = []; for (let k = 0; k < 80; k++) { const l = a + k * d, c = l + d, r = c + d, w = []; let bas = -1; for (let i = 0; i < 256; i++) { const m = mel(i * 16000 / PEN); if (m > l && m < r) { if (bas < 0) bas = i; w.push(m <= c ? (m - l) / (c - l) : (r - m) / (r - c)); } } R.push([bas, new Float32Array(w)]); } return R; })();
const COS = new Float64Array(256).map((_, i) => Math.cos(2 * Math.PI * i / PEN)), SIN = new Float64Array(256).map((_, i) => -Math.sin(2 * Math.PI * i / PEN)), TERS = new Uint16Array(512).map((_, i) => { let r = 0; for (let b = 0; b < 9; b++) if (i >> b & 1) r |= 256 >> b; return r; });
function fft(re, im) { for (let i = 0; i < 512; i++) { const j = TERS[i]; if (j > i) { const a = re[i]; re[i] = re[j]; re[j] = a; const b = im[i]; im[i] = im[j]; im[j] = b; } } for (let s = 2; s <= 512; s <<= 1) { const h = s >> 1, a = 512 / s; for (let i = 0; i < 512; i += s) for (let k = 0; k < h; k++) { const c = COS[k * a], n = SIN[k * a], p = i + k, q = p + h, x = re[q] * c - im[q] * n, y = re[q] * n + im[q] * c; re[q] = re[p] - x; im[q] = im[p] - y; re[p] += x; im[p] += y; } } }
function ozellik(x) {
  const n = x.length, F = Math.floor((n + 80) / 160), O = new Float32Array(F * 80), re = new Float64Array(512), im = new Float64Array(512), y = new Float64Array(400);
  for (let f = 0; f < F; f++) {
    const b = f * 160 + 80 - 200; let o = 0; for (let i = 0; i < 400; i++) { let j = b + i; while (j < 0 || j >= n) j = j < 0 ? -j - 1 : 2 * n - 1 - j; y[i] = x[j]; o += y[i]; } o /= 400; for (let i = 0; i < 400; i++) y[i] -= o;
    re.fill(0); im.fill(0); for (let i = 399; i > 0; i--) re[i] = (y[i] - .97 * y[i - 1]) * W0[i]; re[0] = y[0] * .03 * W0[0]; fft(re, im);
    for (let k = 0; k < 80; k++) { const [s, w] = MEL[k]; let e = 0; for (let i = 0; i < w.length; i++) { const j = s + i; e += (re[j] * re[j] + im[j] * im[j]) * w[i]; } O[f * 80 + k] = Math.log(Math.max(e, 1.1920929e-7)); }
  }
  return [O, F];
}
function hazirla(x, oran) {      // oran > 1: ses kalınlaşır (çocuk sesi için), sonra başa ve sona sessizlik
  const m = Math.floor(x.length * oran), a = 4000, z = 11200, y = new Float32Array(a + m + z); let t = 1e-6; for (const v of x) t = Math.max(t, Math.abs(v)); let r = 12345;
  for (let i = 0; i < m; i++) { const p = i / oran, j = Math.floor(p), k = p - j; y[a + i] = ((x[j] || 0) * (1 - k) + (x[j + 1] || 0) * k) / t * .5; }
  for (let i = 0; i < y.length; i++) { let g = 0; for (let k = 0; k < 4; k++) { r = (r * 1103515245 + 12345) & 0x7fffffff; g += r / 0x7fffffff - .5; } y[i] += g * 1.7e-4; } return y;
}
async function kodla(x) {
  const [O, F] = ozellik(x), D = {}; for (const [ad, b, t] of girdi) if (ad !== 'x') D[ad] = t ? new ort.Tensor('int64', new BigInt64Array(b.reduce((a, c) => a * c, 1)), b) : f32(new Float32Array(b.reduce((a, c) => a * c, 1)), b);
  const C = []; for (let i = 0; i + N <= F; i += ATLA) { const r = await EN.run({ x: f32(O.slice(i * 80, (i + N) * 80), [1, N, 80]), ...D }), e = r[EN.outputNames[0]]; for (let t = 0; t < e.dims[1]; t++) C.push(e.data.slice(t * 320, t * 320 + 320)); EN.outputNames.slice(1).forEach((o, k) => { D[EN.inputNames[k + 1]] = r[o]; }); }
  return C;
}
async function dek(h) { const a = h.length > 1 ? h[h.length - 2] : 0, b = h.length ? h[h.length - 1] : 0, k = a * 1000 + b; let v = onb.get(k); if (!v) { const ad = KD.inputNames[0]; v = (await KD.run({ [ad]: new ort.Tensor('int64', new BigInt64Array([BigInt(a), BigInt(b)]), [1, 2]) }))[dekO].data.slice(0, 320); onb.set(k, v); } return v; }
async function birles(E, D) {      // çiftler: E[i], D[i] → log olasılık satırları
  const n = E.length, a = new Float32Array(n * 320), b = new Float32Array(n * 320); for (let i = 0; i < n; i++) { a.set(E[i], i * 320); b.set(D[i], i * 320); }
  const l = (await BR.run({ [BR.inputNames[0]]: f32(a, [n, 320]), [BR.inputNames[1]]: f32(b, [n, 320]) }))[BR.outputNames[0]].data, V = l.length / n, R = [];
  for (let i = 0; i < n; i++) { const s = l.slice(i * V, i * V + V); let m = -1e9, t = 0; for (const v of s) if (v > m) m = v; for (const v of s) t += Math.exp(v - m); m += Math.log(t); for (let k = 0; k < V; k++) s[k] -= m; R.push(s); } return R;
}
const LT = (a, b) => a < b ? b + Math.log1p(Math.exp(a - b)) : a < -1e29 ? a : a + Math.log1p(Math.exp(b - a));
async function puanla(C, diz) {      // birçok parça dizisini birlikte puanlar; ortak ön ekler bir kez hesaplanır
  const T_ = C.length, on = new Map(); for (const d of diz) for (let u = 0; u <= d.length; u++) { const k = (d[u - 2] || 0) * 1000 + (d[u - 1] || 0); if (!on.has(k)) on.set(k, d.slice(0, u)); }
  const L = new Map(); let E = [], D = [], A = []; const bos = async () => { if (!E.length) return; const r = await birles(E, D); A.forEach((k, i) => { if (!L.has(k)) L.set(k, []); L.get(k).push(r[i]); }); E = []; D = []; A = []; };
  for (const [k, h] of on) { const v = await dek(h); for (let t = 0; t < T_; t++) { E.push(C[t]); D.push(v); A.push(k); } if (E.length > 500) await bos(); } await bos();
  return diz.map(d => { const U = d.length, S = Array.from({ length: U + 1 }, (_, u) => L.get((d[u - 2] || 0) * 1000 + (d[u - 1] || 0))); let a = new Float64Array(U + 1).fill(-1e30); a[0] = 0; for (let t = 0; t < T_; t++) { const y = new Float64Array(U + 1); for (let u = 0; u <= U; u++) { y[u] = a[u] + S[u][t][0]; if (u) y[u] = LT(y[u], a[u - 1] + S[u - 1][t][d[u - 1]]); } a = y; } return a[U]; });
}
async function serbest(C) {
  let H = new Map([['', [[], 0]]]); for (const c of C) { const h = [...H.values()], D = []; for (const [i] of h) D.push(await dek(i)); const L = await birles(h.map(() => c), D), Y = new Map(), ek = (i, p) => { const k = i.join(), v = Y.get(k); if (v) v[1] = LT(v[1], p); else Y.set(k, [i, p]); };
    h.forEach(([i, p], j) => { const l = L[j]; ek(i, p + l[0]); const en = []; for (let k = 3; k < l.length; k++) if (en.length < 6 || l[k] > en[5][0]) { en.push([l[k], k]); en.sort((a, b) => b[0] - a[0]); if (en.length > 6) en.pop(); } en.forEach(([v, k]) => ek([...i, k], p + v)); }); H = new Map([...Y].sort((a, b) => b[1][1] - a[1][1]).slice(0, 4)); }
  const [i, p] = [...H.values()][0]; return [i.map(k => T[k]).join('').replace(/▁/g, ' ').trim(), p];
}
/* hak 0: ilk deneme, 1: ikinci deneme (biraz daha hoşgörülü) */
async function bak(x, w, ada, hak) {
  const es = new Set([w, ...(ES[w] || [])]), dig = [...new Set([...ada, ...Array.from({ length: 14 }, () => KEL[Math.random() * KEL.length | 0])])].filter(v => P[v] && !es.has(v)); let en = null;
  for (const oran of [1, 1.14]) {
    const C = await kodla(hazirla(x, oran)), diz = [[], ...P[w]], yer = [...P[w].map(() => w)]; for (const v of dig) for (const d of P[v]) { diz.push(d); yer.push(v); }
    const s = await puanla(C, diz), [metin, sp] = await serbest(C), bos = s[0]; let h = -1e30, r = -1e30, rk = ''; yer.forEach((v, i) => { const p = s[i + 1]; if (v === w) h = Math.max(h, p); else if (p > r) { r = p; rk = v; } });
    const a = { rakip: h - r, serbest: h - sp, bos: h - bos, metin, duydum: r - sp > -4 && r - h > 5 ? rk : '' }; a.ok = a.rakip > (hak ? -4 : -2) && a.serbest > (hak ? -11 : -9) && a.bos > (metin ? -6 : -3); a.sessiz = !metin && !a.ok; if (!en || a.ok) en = a; if (a.ok) break;
  }
  return en;
}
let sira = Promise.resolve();
onmessage = e => { const m = e.data; sira = sira.then(async () => { try { if (m.kur) { await kur(m.kur); postMessage({ no: m.no, s: true }); } else if (m.test) postMessage({ no: m.no, s: m.test === 'fbank' ? ozellik(m.x) : null }); else postMessage({ no: m.no, s: await bak(m.x, m.w, m.ada, m.hak) }); } catch (h) { postMessage({ no: m.no, h: String(h && h.message || h) }); } }); };
