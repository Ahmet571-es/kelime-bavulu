# aynı adreste Kelime Bavulu'nun kendi çevrimdışı dosyası varken oyun: ilk açılış, indirme, uçak modu, öteki uygulamanın bozulmaması
import threading,http.server,functools,os
from playwright.sync_api import sync_playwright
P=9900+os.getpid()%90; H=functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='/tmp/kok'); srv=http.server.ThreadingHTTPServer(('127.0.0.1',P),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
K='http://127.0.0.1:%d/kelime-bavulu/'%P; er=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); c=b.new_context(viewport={'width':390,'height':800}); pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e))); pg.on('console',lambda m:m.type=='error' and er.append(m.text)); pg.on('response',lambda r:r.status>=400 and er.append('%d %s'%(r.status,r.url)))
    pg.goto(K); pg.evaluate("navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready).then(()=>1)"); pg.wait_for_timeout(1500); pg.reload(); pg.wait_for_timeout(1000); print('bavulu sw:',pg.evaluate("navigator.serviceWorker.controller&&navigator.serviceWorker.controller.scriptURL"))
    pg.goto(K+'oyun/'); pg.wait_for_timeout(2500); print('başlık',pg.title(),'| ilk denetleyen',pg.evaluate("navigator.serviceWorker.controller&&navigator.serviceWorker.controller.scriptURL")); pg.reload(); pg.wait_for_timeout(1000); print('sonra',pg.evaluate("navigator.serviceWorker.controller.scriptURL"))
    pg.click('#ayr'); pg.click('#y5'); pg.wait_for_function("document.querySelector('#ind')&&document.querySelector('#ind').textContent.includes('Hepsi')",timeout=60000); print(pg.inner_text('#ind')); pg.click('#penk')
    print('önbellek',pg.evaluate("caches.keys()")); srv.shutdown(); srv.server_close(); c.set_offline(True)
    pg.evaluate("()=>{const w={},lv={},t=Math.floor((Date.now()+108e5)/864e5);for(let i=0;i<40;i++){lv[i]=3;ADALAR[i].k.forEach(k=>w[k[0]]={s:2,d:t+3})}localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify({v:2,hik:1,lv,w}))}"); pg.reload(); pg.wait_for_timeout(1000); print('uçak modunda',pg.title(),pg.inner_text('#ana').replace('\n',' | ')); print('uçak modunda dinleme motoru:',pg.evaluate('Kulak.VAR'),pg.evaluate('Kulak.yukle()')); pg.click('#ana'); pg.wait_for_selector('.kop',timeout=9000); pg.wait_for_timeout(400); print('oyun açıldı, resim:',pg.evaluate("[...document.querySelectorAll('#alan img')].every(i=>i.naturalWidth>0)"))
    pg.goto(K); pg.wait_for_timeout(1500); print('Kelime Bavulu uçak modunda:',pg.title()); b.close()
print('hatalar',list(dict.fromkeys(er))[:8])
