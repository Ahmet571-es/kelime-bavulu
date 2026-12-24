from dene import *
from PIL import Image
S=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); pg=sayfa(b,390,760)
    def c(n): pg.wait_for_timeout(350); f='/tmp/y_%d.png'%len(S); pg.screenshot(path=f); S.append(f)
    pg.evaluate("""()=>{const w={},lv={},t=Math.floor((Date.now()+108e5)/864e5);for(let i=0;i<3;i++){lv[i]=1+i;ADALAR[i].k.forEach((k,j)=>w[k[0]]={s:1+j%5,d:i==0?t-j:t+3})};localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify({hik:1,lv,w,para:420,gun:t-1,seri:4}))}"""); pg.reload(); pg.wait_for_timeout(600)
    c('h'); pg.click('#bSap'); c('sus'); pg.click('.mal button[data-i="7"]'); pg.wait_for_timeout(200); pg.click('.mal button[data-i="4"]'); c('sus2'); pg.click('#penk'); 
    pg.click('#bCanta'); c('canta'); pg.click('#penk'); pg.click('.ada[data-i="1"]'); c('ada'); pg.click('#penk'); pg.click('.ada[data-i="4"]'); c('kilit')
    pg.click('#ana'); pg.wait_for_timeout(300); c('savun')
    pg.wait_for_selector('.arena')
    t=0; ilk=set(); kez={}
    while not pg.query_selector('#s2') and t<900:
        t+=1; pg.wait_for_timeout(60); q=pg.evaluate("()=>document.querySelector('#alan').dataset.soru")
        if pg.query_selector('.cv .dgm'): pg.click('.cv .dgm'); continue
        if pg.query_selector('.hrf'): pg.evaluate("""q=>{const n=document.querySelectorAll('.vg.dolu').length;const e=[...document.querySelectorAll('.hrf:not(.git)')].find(b=>b.dataset.c==q[n]);e&&e.click()}""",q); continue
        if pg.query_selector('.sec button'):
            y = not ilk; (ilk.add(q), print('yanlış:',q)) if y else 0
            pg.evaluate("""([q,y])=>{const e=[...document.querySelectorAll('.sec button')].find(b=>(b.dataset.w!=q)==y);e&&e.click()}""",[q,y]); pg.wait_for_timeout(200)
    c('savunson'); print(pg.evaluate("()=>{const s=JSON.parse(localStorage.getItem('bavi-kelime-oyunu-1'));const t=Math.floor((Date.now()+108e5)/864e5);return JSON.stringify([s.seri,s.sav-t,Object.fromEntries(ADALAR[0].k.map(k=>[k[0],[s.w[k[0]].s,s.w[k[0]].d-t]]))])}"))
    pg.click('#s2'); pg.click('#bYil'); c('yil'); pg.click('#yb'); pg.wait_for_timeout(300); c('yil2')
    for i in range(25):
        pg.evaluate("""()=>{const t=document.querySelector('.sor b').textContent;const q=ADALAR.flatMap(a=>a.k).find(k=>k[1]==t)?.[0];const e=[...document.querySelectorAll('.sec button')].find(b=>!q||b.dataset.w==q);e&&e.click()}"""); pg.wait_for_timeout(420)
    c('yil3'); pg.wait_for_selector('#s2',timeout=65000); c('yilson')
    pg.click('#s2'); pg.click('#ana'); pg.wait_for_selector('.kop',timeout=9000); pg.wait_for_timeout(400); c('kop'); pg.click('#cik'); pg.wait_for_timeout(3000); c('cikis')
    # klavye, çıkışta kalan iş yok mu
    b.close()
for e in dict.fromkeys(errs): print(e)
im=Image.new('RGB',(390*7,760*2))
for i,f in enumerate(S): im.paste(Image.open(f),(i%7*390,i//7*760))
im.save('/tmp/top_d.png')
