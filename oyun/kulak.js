'use strict';
/* Mikrofon ve kelime tanıma (ana taraf). Ses cihazdan çıkmaz: s/ klasöründeki küçük model tarayıcının içinde çalışır. */
const Kulak = (() => {
  const VAR = !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.Worker && window.WebAssembly && window.DecompressionStream && isSecureContext) && !(window.claude && window.claude.hot) && !/claude/.test(location.hostname);
  const DOSYA = ['ort.js', 'motor.js', 'ort.bin', 'dinle.bin', 'kod.bin', 'birles.bin', 'parca.json'].map(d => 's/' + d); let isci = null, hazir = null, no = 0, yuzde = 0, akim = null, bitir = null; const bek = new Map();
  const sor = (m, tr) => new Promise((t, x) => { const n = ++no; bek.set(n, [t, x]); isci.postMessage({ ...m, no: n }, tr || []); });
  const TOP = 8.4e6; let inen = 0;
  async function al(u) { const r = await fetch(u); if (!r.ok) throw Error(u); if (!r.body) { const b = await r.arrayBuffer(); inen += b.byteLength; return b; } const o = r.body.getReader(), p = []; let n = 0; for (;;) { const { done, value } = await o.read(); if (done) break; p.push(value); n += value.length; inen += value.length; yuzde = Math.min(99, Math.round(inen / TOP * 100)); } const b = new Uint8Array(n); n = 0; for (const x of p) { b.set(x, n); n += x.length; } return b.buffer; }
  function yukle() {
    if (hazir) return hazir; inen = 0;
    return hazir = (async () => {
      const [o, m, w, d, k, b, p] = await Promise.all(DOSYA.map(al)), M = t => new TextDecoder().decode(t);
      const wasm = URL.createObjectURL(new Blob([await new Response(new Blob([w]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()], { type: 'application/wasm' })), pr = JSON.parse(M(p));
      isci = new Worker(URL.createObjectURL(new Blob([M(o), '\n', M(m)], { type: 'text/javascript' }))); isci.onmessage = e => { const v = e.data, q = bek.get(v.no); if (!q) return; bek.delete(v.no); v.h ? q[1](Error(v.h)) : q[0](v.s); }; isci.onerror = e => { for (const q of bek.values()) q[1](Error(e.message || 'isci')); bek.clear(); };
      await sor({ kur: { wasm, dinle: d, kod: k, birles: b, parca: pr, boyut: pr.b } }, [d, k, b]); yuzde = 100; return true;
    })().catch(e => { hazir = null; yuzde = 0; if (isci) isci.terminate(); isci = null; throw e; });
  }
  const kapat = () => { if (bitir) bitir('iptal'); if (akim) { akim.getTracks().forEach(t => t.stop()); akim = null; if (navigator.audioSession) try { navigator.audioSession.type = 'playback'; } catch (e) {} } };
  const ISL = 'registerProcessor("kulak",class extends AudioWorkletProcessor{process(i){const c=i[0][0];if(c)this.port.postMessage(c.slice(0));return true}})'; let islemci = null;
  async function izin() { if (navigator.audioSession) try { navigator.audioSession.type = 'play-and-record'; } catch (e) {} akim = await navigator.mediaDevices.getUserMedia({ audio: { channelCount: 1, echoCancellation: false, noiseSuppression: false, autoGainControl: true } }); return akim; }
  /* Konuşma bitene kadar dinler. Döner: Float32Array (16 kHz) ya da 'sessiz' / 'iptal' */
  async function dinle(ac, duzey, basladi) {
    kapat(); const st = await izin(), kay = ac.createMediaStreamSource(st), sus = ac.createGain(); sus.gain.value = 0; sus.connect(ac.destination); let dug; const hz = ac.sampleRate, P = []; let top = 0, zem = null, ses = 0, sessiz = 0, bas = -1, son = -1, bitti; const sonuc = new Promise(t => bitti = t); bitir = bitti;
    const isle = c => { let e = 0; for (const v of c) e += v * v; P.push(c); top += c.length; isle.e = (isle.e || 0) + e; isle.n = (isle.n || 0) + c.length; if (isle.n < hz * .02) return; const r = Math.sqrt(isle.e / isle.n), s = isle.n / hz; isle.e = isle.n = 0; const z = top / hz;
      if (z < .12) return; if (zem === null) zem = Math.min(r, .02); const es = Math.max(.007, zem * 3.2); if (r < es) zem += (r - zem) * (r < zem ? .3 : .03); duzey(Math.min(1, r / Math.max(.06, es * 2.5)));
      if (r > es) { ses += s; sessiz = 0; if (ses > .06 && bas < 0) { bas = top - Math.round((ses + .25) * hz); basladi && basladi(); } if (bas >= 0) son = top; } else { sessiz += s; if (bas < 0) { if (sessiz > .12) ses = 0; } }
      if (bas >= 0 && (sessiz > .65 || z - bas / hz > 4)) bitti('tamam'); else if (bas < 0 && z > 6) bitti('sessiz'); };
    try {
      if (ac.audioWorklet) { islemci = islemci || ac.audioWorklet.addModule(URL.createObjectURL(new Blob([ISL], { type: 'text/javascript' }))); await islemci; dug = new AudioWorkletNode(ac, 'kulak', { numberOfInputs: 1, numberOfOutputs: 1, channelCount: 1, channelCountMode: 'explicit' }); dug.port.onmessage = e => isle(e.data); }
      else { dug = ac.createScriptProcessor(2048, 1, 1); dug.onaudioprocess = e => isle(e.inputBuffer.getChannelData(0).slice(0)); }
      kay.connect(dug); dug.connect(sus); const r = await sonuc; if (r === 'iptal' || r === 'sessiz' || bas < 0) return r === 'iptal' ? r : 'sessiz';
      const x = new Float32Array(top); let n = 0; for (const c of P) { x.set(c, n); n += c.length; } const y = x.subarray(Math.max(0, bas), Math.min(top, son + Math.round(.22 * hz))), of = new OfflineAudioContext(1, Math.ceil(y.length * 16000 / hz), 16000), b = of.createBuffer(1, y.length, hz); b.copyToChannel(y, 0); const q = of.createBufferSource(); q.buffer = b; q.connect(of.destination); q.start(); return (await of.startRendering()).getChannelData(0).slice(0);
    } finally { bitir = null; try { kay.disconnect(); dug && dug.disconnect(); sus.disconnect(); } catch (e) {} kapat(); }
  }
  return { VAR, DOSYA, yukle, izin, kapat, dinle, sor, tamam: () => bitir && bitir('tamam'), bak: (x, w, ada, hak) => sor({ x, w, ada, hak }), get yuzde() { return yuzde; }, get hazir() { return yuzde === 100; } };
})();
