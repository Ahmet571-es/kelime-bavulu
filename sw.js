const V = "kb-8b860e19a0";
const SES = "kb-ses-1";
/* Kelime Bavulu service worker — Ahmet571-es/ingilizce sw.js'den uyarlandı (11 Aralık 2026). İlk satır build.py tarafından yazılır.
   Sayfa önce cihazdaki kopyadan açılır. Yeni sürüm, bu dosya değişince arkada iner (install) ve bir sonraki açılışta geçerli olur.
   İnen sayfa bu sürümün sayfası değilse (yayın yarıda yakalandıysa) kurulum vazgeçer; tarayıcı sonraki açılışta yeniden dener.
   Sesler (a/<numara>.mp3) ayrı ve kalıcı bir önbellekte (SES) durur; sürüm değişince silinmez. Önbellekte olan ses internetsiz de çalar;
   olmayan ses ağdan bir kez bütünüyle indirilip önbelleğe konur (dinlenen her ses kendiliğinden telefonda kalır). Ses öğeleri parça (Range)
   ister; önbellekten verilen sese 206 ile parça döner (Safari bunu ister). Önbellekteki bir ses düzeltilmiş olabilir diye, internet varken
   her oturumda bir kez If-None-Match ile sorulur; değişmişse yenisi konur. Sayfanın "Sesleri telefona indir" düğmesi sesleri ?dl ile
   doğrudan ağdan çeker ve SES'e kendisi koyar (service worker o isteklere karışmaz). */
const hex = b => Array.from(new Uint8Array(b)).map(x => x.toString(16).padStart(2, "0")).join("");
self.addEventListener("install", e => { e.waitUntil((async () => {
  const res = await fetch(new Request("./", {cache: "reload"}));
  if (!res.ok || res.redirected) throw new Error("sayfa alınamadı");
  const h = hex(await crypto.subtle.digest("SHA-256", await res.clone().arrayBuffer())).slice(0, 10);
  if ("kb-" + h !== V) throw new Error("sayfa bu sürümün değil");
  const c = await caches.open(V);
  await c.put("./", res);
  await c.addAll(["manifest.json", "icon-192.png", "apple-touch-icon.png"].map(u => new Request(u, {cache: "reload"}))).catch(() => {});
  await self.skipWaiting();
})()); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V && k !== SES).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
const BASE = new URL("./", location).pathname;
async function part(res, r){
  const rg = r.headers.get("range"), m = rg && /^bytes=(\d*)-(\d*)$/.exec(rg.trim());
  if (!m || (!m[1] && !m[2])) return res;
  const b = await res.blob(), n = b.size;
  let s = m[1] ? +m[1] : Math.max(0, n - +m[2]), t = m[1] && m[2] ? Math.min(+m[2], n - 1) : n - 1;
  if (s >= n || t < s) return new Response(null, {status: 416, headers: {"Content-Range": "bytes */" + n}});
  return new Response(b.slice(s, t + 1), {status: 206, headers: {"Content-Type": res.headers.get("Content-Type") || "audio/mpeg",
    "Content-Range": "bytes " + s + "-" + t + "/" + n, "Content-Length": String(t - s + 1), "Accept-Ranges": "bytes"}});
}
const asked = new Set();
function fresh(key, m){
  const et = m.headers.get("ETag");
  if (asked.has(key) || !et || self.navigator.onLine === false) return;
  asked.add(key);
  fetch(key, {cache: "no-store", headers: {"If-None-Match": et}}).then(res => { if (res.status === 200) return caches.open(SES).then(c => c.put(key, res)); }).catch(() => {});
}
async function sound(r, key){
  const m = await caches.match(key, {ignoreVary: true});
  if (m) { fresh(key, m); return part(m, r); }
  const res = await fetch(key);
  if (res.status !== 200) return res;
  await caches.open(SES).then(c => c.put(key, res.clone())).catch(() => {});
  return part(res, r);
}
self.addEventListener("fetch", e => {
  const r = e.request; if (r.method !== "GET") return;
  const u = new URL(r.url); if (u.origin !== location.origin) return;
  const net = () => fetch(r).then(res => { if (res.status === 200) { const cp = res.clone(); caches.open(V).then(c => c.put(r, cp)).catch(() => {}); } return res; });
  const p = u.pathname.indexOf(BASE) === 0 ? u.pathname.slice(BASE.length) : null;
  const page = p === "" || p === "index.html";
  if (p && /^a\/\d+\.mp3$/.test(p)) { if (!u.search) e.respondWith(sound(r, u.origin + u.pathname).catch(() => Response.error())); }
  else if (page || p === "manifest.json" || /^(icon-\d+|apple-touch-icon)\.png$/.test(p || ""))
    e.respondWith(caches.open(V).then(c => c.match(page ? "./" : r)).then(m => m || net()).catch(() => net()));
  else e.respondWith(net().catch(() => caches.match(r).then(m => m || Response.error())));
});
