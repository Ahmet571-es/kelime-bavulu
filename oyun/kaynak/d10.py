from dene import *
from PIL import Image
import json,time
eski=http.server.ThreadingHTTPServer(('127.0.0.1',PORT+1000),functools.partial(type('Z',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='/home/claude/site_oyun')); threading.Thread(target=eski.serve_forever,daemon=True).start()
S=[]
COPY="()=>{Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{window._k=t}},configurable:true});document.querySelector('#y2').click();return new Promise(r=>setTimeout(()=>r(window._k),200))}"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    # 620'lik sürümden yedek kodu → 700'lük sürüm
    c0=b.new_context(viewport={'width':390,'height':800}); q=c0.new_page(); q.goto('http://127.0.0.1:%d/index.html'%(PORT+1000)); q.wait_for_timeout(500)
    q.evaluate("""()=>{const w={},lv={},t=Math.floor((Date.now()+108e5)/864e5);for(let i=0;i<25;i++){lv[i]=1+i%3;ADALAR[i].k.forEach((k,j)=>w[k[0]]={s:1+(i+j)%6,d:t+j})}localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify({hik:1,lv,w,para:77,cur:{ada:25,st:'h'},cik:['c_panda']}))}"""); q.reload(); q.wait_for_timeout(500); print('eski sürüm ana:',q.inner_text('#ana').replace('\n',' | ')); q.click('#ayr'); kod=q.evaluate(COPY); ew=json.loads(q.evaluate("localStorage.getItem('bavi-kelime-oyunu-1')"))
    pg=sayfa(b,390,800); pg.evaluate("localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify({hik:1,v:2}))"); pg.reload(); pg.wait_for_timeout(500); pg.click('#ayr'); pg.fill('#yk',kod); pg.click('#y3'); pg.wait_for_timeout(600); n=json.loads(pg.evaluate("localStorage.getItem('bavi-kelime-oyunu-1')"))
    print('kelimeler aynı:',n['w']==ew['w'],'| yıldızlar:',all(str(int(i)+(8 if int(i)>=20 else 0)) in n['lv'] and n['lv'][str(int(i)+(8 if int(i)>=20 else 0))]==v for i,v in ew['lv'].items()),'| kaldığı ada',ew['cur'],'→',n['cur'],'| ana:',pg.inner_text('#ana').replace('\n',' | '))
    pg.click('#ayr'); kod2=pg.evaluate(COPY); pg.click('#penk'); 
    def c(): pg.wait_for_timeout(450); f='/tmp/x_%d.png'%len(S); pg.screenshot(path=f); S.append(f)
    pg.evaluate("""()=>{const w={},lv={},t=Math.floor((Date.now()+108e5)/864e5);for(let i=0;i<4;i++){lv[i]=3;ADALAR[i].k.forEach((k,j)=>w[k[0]]={s:i==1?5:i==2?(j<9?5:4):3,d:i==2&&j==9?t:t+9})};localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify({v:2,hik:1,lv,w,para:40}))}"""); pg.reload(); pg.wait_for_timeout(1800); pg.evaluate("document.querySelector('#kaydir').scrollTop=300"); c()
    pg.click('#bavH'); pg.wait_for_timeout(500); c(); t=pg.inner_text('#bavS p b'); w=pg.evaluate("t=>ADALAR.flatMap(a=>a.k).find(k=>k[1]==t)[0]",t); pg.click('#bavS button[data-w="%s"]'%w); c(); pg.wait_for_timeout(1300); print('bavi sorusu kapandı',pg.query_selector('#bavS') is None,pg.inner_text('#hud').replace('\n',' '))
    pg.click('#ana'); t0=time.time(); pg.wait_for_selector('.arena')
    while not pg.query_selector('#s2') and time.time()-t0<60:
        pg.wait_for_timeout(60); z=pg.evaluate("()=>document.querySelector('#alan').dataset.soru")
        if pg.query_selector('.hrf'): pg.evaluate("""q=>{const n=document.querySelectorAll('.vg.dolu').length;const e=[...document.querySelectorAll('.hrf:not(.git)')].find(b=>b.dataset.c==q[n]);e&&e.click()}""",z)
        elif pg.query_selector('.sec button'): pg.evaluate("""q=>{const e=[...document.querySelectorAll('.sec button')].find(b=>b.dataset.w==q);e&&e.click()}""",z)
    c(); print('savunma sonu:',pg.inner_text('.sonuc p')); pg.click('#s2'); pg.wait_for_timeout(400); pg.evaluate("document.querySelector('#kaydir').scrollTop=420"); c()
    pg.click('#gorB'); c(); pg.click('#penk'); pg.evaluate("()=>{const s=JSON.parse(localStorage.getItem('bavi-kelime-oyunu-1'));s.gv={g:Math.floor((Date.now()+108e5)/864e5),n:44,k:13,t:1,b:0,al:[1,1,1],sn:0};localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify(s))}"); pg.reload(); pg.wait_for_timeout(700); pg.click('#gorB',force=True); pg.wait_for_timeout(200); pg.click('#gs',force=True); c(); b.close()
for e in dict.fromkeys(errs): print(e)
im=Image.new('RGB',(390*len(S),800)); [im.paste(Image.open(f),(i*390,0)) for i,f in enumerate(S)]; im.save('/tmp/top_x.png')
