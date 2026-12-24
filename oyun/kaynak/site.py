# GitHub sürümü: aynı dosyalar + başlık etiketleri, manifest, simgeler, çevrimdışı dosyası
import os,shutil,json,hashlib,re
O='/home/claude/oyun/'; D='/home/claude/site_oyun/'; URL='https://ahmet571-es.github.io/kelime-bavulu/oyun/'
shutil.rmtree(D,ignore_errors=True); shutil.copytree(O,D); os.makedirs(D,exist_ok=True)
for f in ('icon-192.png','icon-512.png','apple-touch-icon.png','kapak.jpg'): shutil.copy('/home/claude/work/site/'+f,D+f)
bas=f'''<meta name="description" content="700 İngilizce kelimeyi oyunla ezberleten ücretsiz oyun. Çocuk, yetişkin herkes için. Üyelik yok, reklam yok, internetsiz de oynanır.">
<meta property="og:type" content="website"><meta property="og:title" content="Bavi ve Unutkan: İngilizce kelime oyunu"><meta property="og:description" content="700 İngilizce kelimeyi oynayarak ezberle. Ücretsiz, üyelik yok.">
<meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}kapak.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="tr_TR"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{URL}"><link rel="manifest" href="manifest.json"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="apple-touch-icon.png"><meta name="theme-color" content="#ffb36b"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Bavi">'''
h=open(D+'index.html').read(); assert '<!--SITE-->' in h; h=h.replace('<!--SITE-->',bas); open(D+'index.html','w').write(h)
json.dump({'name':'Bavi ve Unutkan','short_name':'Bavi','description':'700 İngilizce kelimeyi oyunla ezberle','lang':'tr','start_url':'./','scope':'./','display':'standalone','orientation':'portrait','background_color':'#ffb36b','theme_color':'#ffb36b','icons':[{'src':'icon-192.png','sizes':'192x192','type':'image/png','purpose':'any'},{'src':'icon-512.png','sizes':'512x512','type':'image/png','purpose':'any maskable'}]},open(D+'manifest.json','w'),ensure_ascii=False,indent=1)
cek=['index.html','kelimeler.js','cizim.js','kulak.js','oyun.js','s/motor.js','s/parca.json','manifest.json','icon-192.png']+['f/'+x for x in sorted(os.listdir(D+'f'))]+['i/'+x for x in sorted(os.listdir(D+'i'))]; pk=['p/'+x for x in sorted(os.listdir(D+'p'))]
oz=lambda l: hashlib.sha256(b''.join(open(D+x,'rb').read() for x in l)).hexdigest()[:10]
sw=f'''const V = "bavi-{oz(cek)}", P = "bavi-paket-2fe98624c4";
/* Bavi ve Unutkan çevrimdışı dosyası (work: kaynak/site.py yazar). Çekirdek dosyalar kurulumda, ada paketleri (p/) ve dinleme motoru (s/*.bin, s/ort.js; içerikleri değişmez) ilk kullanımda cihaza iner.
   Paket adları değişmez (yeni ada = yeni numara), bu yüzden paket önbelleği sürümler arasında korunur; bir paketin İÇERİĞİ değişirse P değiştirilmeli.
   Yalnız "bavi-" ile başlayan önbelleklere dokunur; aynı adresteki öteki uygulamaların (Kelime Bavulu) önbelleklerine karışmaz. */
const CEK = {json.dumps(['./']+cek[1:])};
self.addEventListener("install", e => e.waitUntil(caches.open(V).then(c => c.addAll(CEK.map(u => new Request(u, {{cache: "reload"}})))).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("bavi-") && k !== V && k !== P).map(k => caches.delete(k)))).then(() => self.clients.claim())));
const KOK = new URL("./", location).pathname;
self.addEventListener("fetch", e => {{
  const r = e.request, u = new URL(r.url); if (r.method !== "GET" || u.origin !== location.origin || !u.pathname.startsWith(KOK)) return;
  const y = u.pathname.slice(KOK.length);
  if (y.startsWith("p/") || y.startsWith("s/") && !CEK.includes(y)) return e.respondWith(caches.open(P).then(c => c.match(u.pathname).then(m => m || fetch(u.pathname, {{cache: "no-cache"}}).then(s => {{ if (s.status === 200) c.put(u.pathname, s.clone()).catch(() => {{}}); return s; }}))));
  const ana = r.mode === "navigate" || y === "" || y === "index.html";
  e.respondWith(caches.open(V).then(c => c.match(ana ? "./" : r, {{ignoreSearch: true}})).then(m => m || fetch(r)).catch(() => fetch(r)));
}});
'''
open(D+'sw.js','w').write(sw); print(oz(cek),oz(pk),sum(len(f) for _,_,f in os.walk(D)),'dosya')
