from dene import *
from PIL import Image
import time,random
S=[]
SAVE="""([n,due,fin])=>{const w={},lv={},t=Math.floor((Date.now()+108e5)/864e5);for(let i=0;i<n;i++){lv[i]=1+i%3;ADALAR[i].k.forEach((k,j)=>w[k[0]]={s:1+(i+j)%6,d:(i*10+j)%due==0?t-1:t+2+j})};localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify({v:2,hik:1,lv,w,para:500,gun:t-1,seri:9,final:fin,cik:['c_panda','c_mosque','c_robot']}))}"""
def duello(pg,lim=120):
    t0=time.time()
    while not pg.query_selector('#s2') and time.time()-t0<lim:
        pg.wait_for_timeout(60); q=pg.evaluate("()=>document.querySelector('#alan').dataset.soru")
        if pg.query_selector('.cv .dgm'): pg.click('.cv .dgm'); continue
        if pg.query_selector('.hrf'): pg.evaluate("""q=>{const n=document.querySelectorAll('.vg.dolu').length;const e=[...document.querySelectorAll('.hrf:not(.git)')].find(b=>b.dataset.c==q[n]);e&&e.click()}""",q); continue
        if pg.query_selector('.sec button'): pg.evaluate("""q=>{const e=[...document.querySelectorAll('.sec button')].find(b=>b.dataset.w==q);e&&e.click()}""",q); pg.wait_for_timeout(150)
    return round(time.time()-t0)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); pg=sayfa(b,390,800)
    def c(n): pg.wait_for_timeout(450); f='/tmp/v_%d.png'%len(S); pg.screenshot(path=f); S.append(f)
    def yukle(*a): pg.evaluate(SAVE,list(a)); pg.reload(); pg.wait_for_timeout(700)
    yukle(33,9,0); c('h'); print('ana',pg.inner_text('#ana').replace('\n',' | '))
    pg.click('#ana'); pg.wait_for_selector('.arena',timeout=15000); print('savunma sn',duello(pg)); c('sav'); pg.click('#s2'); pg.wait_for_timeout(500); c('kalan'); print('kalan',pg.inner_text('#kalan'),'| ana',pg.inner_text('#ana').replace('\n',' | '))
    pg.click('#bCanta'); pg.wait_for_timeout(200); pg.click('details summary'); pg.wait_for_timeout(1200); c('canta'); pg.click('#penk')
    pg.click('#ayr'); c('ayar'); pg.evaluate("()=>document.querySelector('#penic').scrollTop=9999"); c('ayar2')
    k=pg.evaluate("()=>{const o=navigator.clipboard;Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{window._k=t}},configurable:true});document.querySelector('#y2').click();return new Promise(r=>setTimeout(()=>r(window._k),200))}"); once=pg.evaluate("()=>localStorage.getItem('bavi-kelime-oyunu-1')"); print('yedek uzunluğu',len(k))
    pg.click('#y4'); pg.click('#y4'); pg.wait_for_timeout(500); print('silindi',pg.inner_text('#hud').replace('\n',' '),'|',pg.inner_text('#ana').replace('\n',' | ')); 
    pg.click('#ayr'); pg.fill('#yk','bozuk kod'); pg.click('#y3'); pg.wait_for_timeout(200); print('bozuk:',pg.inner_text('#tost')); pg.fill('#yk',k); pg.click('#y3'); pg.wait_for_timeout(500)
    son=pg.evaluate("()=>localStorage.getItem('bavi-kelime-oyunu-1')"); import json; A,B=json.loads(once),json.loads(son); print('yedek aynı mı',A['w']==B['w'],A['lv']==B['lv'],all(A.get(x)==B.get(x) for x in A if x not in('w','lv')))
    yukle(70,500,0); pg.evaluate("()=>{const s=JSON.parse(localStorage.getItem('bavi-kelime-oyunu-1'));s.sav=Math.floor((Date.now()+108e5)/864e5);localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify(s))}"); pg.reload(); pg.wait_for_timeout(700); c('kaleharita'); print('ana',pg.inner_text('#ana').replace('\n',' | ')); pg.click('#ana'); c('kale'); pg.click('#kb'); pg.wait_for_selector('.arena',timeout=20000); print('kale sn',duello(pg,200)); c('diploma'); pg.click('#s2'); pg.wait_for_timeout(500); c('sonharita'); pg.click('#bYil'); pg.wait_for_timeout(300); pg.click('#yb'); pg.wait_for_timeout(1500); c('yil')
    b.close()
for e in dict.fromkeys(errs): print(e)
im=Image.new('RGB',(390*6,800*((len(S)+5)//6)))
for i,f in enumerate(S): im.paste(Image.open(f),(i%6*390,i//6*800))
im.save('/tmp/top_v.png')
