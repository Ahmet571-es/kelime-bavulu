'use strict';
/* Yalnız Android uygulamasında yüklenir (oyun.js'ten önce). Köprü: Oyun.java içindeki Telefon. */
(() => {
  const T = window.Telefon, KEY = 'bavi-kelime-oyunu-1', kok = document.documentElement.style, $ = s => document.querySelector(s), acik = s => { const e = $(s); return e && !e.hidden ? e : null; };
  window.kenar = (u, a) => { kok.setProperty('--ust', u + 'px'); kok.setProperty('--alt', a + 'px'); dispatchEvent(new Event('resize')); };
  window.geri = () => {
    const b = $('#bavS'); if (b) { b.remove(); return true; }
    if (acik('#hik')) return false;
    if (acik('#pen')) { $('#penk').click(); return true; }
    if (acik('#sahne')) { $('#cik').click(); return true; }
    return false;
  };
  if (!T) return;
  const [u, a] = T.kenar().split(',').map(Number); window.kenar(u, a);
  // İlerleme ikinci bir yerde daha durur: telefon yedeğine o girer, WebView verisi silinirse oradan geri gelir.
  try { const y = T.oku(); if (!localStorage.getItem(KEY) && y) localStorage.setItem(KEY, y); } catch (e) {}
  const P = Storage.prototype, yaz = P.setItem, sil = P.removeItem;
  P.setItem = function (k, v) { try { yaz.call(this, k, v); } finally { if (this === localStorage && k === KEY) T.kaydet(String(v)); } };
  P.removeItem = function (k) { sil.call(this, k); if (this === localStorage && k === KEY) T.kaydet(''); };
  Object.defineProperty(navigator, 'clipboard', { value: { writeText: async s => T.kopyala(String(s)) }, configurable: true });
})();
