# Söyleme bölümleri: doğru, iki kez yanlış, sessizlik, bilemedim, konuşamam, izin yok, küçük ekran ve bilgisayar
from dene import *
from mikses import yazdir
from PIL import Image
import time,soundfile as sf,numpy as np,os
F='/tmp/mik_d11.wav'; AR=['--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-audio-capture='+F]
from importlib.machinery import SourceFileLoader
OVER=open('d2.py').read().split('OVER="""')[1].split('"""')[0]
yazdir('cat',F)
def bekle(pg,k,ms=15000): pg.wait_for_function(k,timeout=ms)
def soru(pg): return pg.evaluate("document.querySelector('#alan').dataset.soru")
def yon(pg): return pg.inner_text('.yonerge')
def tas(pg,ad):
    for o in pg.evaluate(OVER): print('  TAŞMA',ad,o)
def soyle(pg,w):
    if w is None: x=np.random.randn(48000*9).astype('f4')*.0015; sf.write(F,x,48000,subtype='PCM_16')
    else: yazdir(w,F)
    pg.click('.mkb'); pg.wait_for_timeout(300); bekle(pg,"()=>{const b=document.querySelector('.mkb');return !b||!(b.classList.contains('d')||b.disabled)}"); pg.wait_for_timeout(150)
with sync_playwright() as p:
    for W,H in ((1365,676),(360,640),(390,844)):
        b=p.chromium.launch(args=AR); pg=sayfa(b,W,H); S=[]
        def c(ad): pg.wait_for_timeout(250); f='/tmp/k_%d.png'%len(S); pg.screenshot(path=f); S.append(f); tas(pg,ad)
        pg.evaluate("localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify({v:2,hik:1,mik:1,lv:{},w:{},cur:{ada:0,st:'e'}}))"); pg.reload(); pg.wait_for_timeout(500); pg.click('#ana'); t=time.time(); bekle(pg,"()=>document.querySelector('.mkb')"); print(W,H,'perde açıldı',round(time.time()-t,1),'sn')
        K=pg.evaluate("ADALAR[0].k.map(k=>k[0])"); w=soru(pg); c('perde'); soyle(pg,None); print('sessiz →',yon(pg)); c('sessiz'); soyle(pg,w); print('doğru',w,'→',yon(pg)); c('dogru')
        bekle(pg,"w=>document.querySelector('.mkb')&&document.querySelector('#alan').dataset.soru!='%s'"%w); w2=soru(pg); yan=[k for k in K if k!=w2][3]; soyle(pg,yan); print(w2,'yerine',yan,'→',yon(pg)); c('yanlis1'); soyle(pg,yan); print('ikinci yanlış →',yon(pg)); c('yanlis2')
        bekle(pg,"w=>document.querySelector('.mkb')"); w3=soru(pg); pg.click('[data-m=gec]'); pg.wait_for_timeout(300); print('bilemedim',w3,'→',yon(pg)); t=time.time(); harf=0
        while time.time()-t<40 and not harf:
            pg.wait_for_timeout(150)
            if pg.query_selector('.pdg .hrf'): harf=1; print('harfle sorulan',soru(pg),'(iki kez yanlış söylenen',w2+')',yon(pg)); c('harf')
            elif pg.query_selector('.mkb:not([disabled])') and not pg.query_selector('.mkb.d'): soyle(pg,soru(pg))
        w4=soru(pg)
        for ch in w4: pg.evaluate("c=>[...document.querySelectorAll('.pdg .hrf:not(.git)')].find(b=>b.dataset.c==c).click()",ch); pg.wait_for_timeout(60)
        pg.wait_for_timeout(300); print('harfle doğru →',yon(pg)); bekle(pg,"()=>document.querySelector('.mkb')"); pg.click('[data-m=kapat]'); pg.wait_for_timeout(500); print('konuşamam →',yon(pg)); c('kapat')
        pg.click('#cik'); pg.wait_for_timeout(300); pg.click('#ayr'); pg.wait_for_timeout(200); print('ayar:',pg.inner_text('#y7')); c('ayar'); pg.click('#y7'); print(pg.inner_text('#y7')); pg.click('#penk')
        # dinlerken çıkış: mikrofon kapanmalı
        pg.evaluate("()=>{const g=navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices);window._a=[];navigator.mediaDevices.getUserMedia=async o=>{const s=await g(o);_a.push(s);return s}}"); pg.click('#ana'); bekle(pg,"()=>document.querySelector('.mkb')"); yazdir('cat',F); pg.click('.mkb'); pg.wait_for_timeout(350); pg.click('#cik'); pg.wait_for_timeout(300); print('çıkınca mikrofon:',pg.evaluate("_a.map(s=>s.getTracks().map(t=>t.readyState))"),'harita',pg.evaluate("!document.querySelector('#harita').hidden"))
        h=max(1,len(S)); im=Image.new('RGB',(W*min(4,h) if W>900 else W*h,H*((h+3)//4) if W>900 else H),'white'); [im.paste(Image.open(f),((i%4*W,i//4*H) if W>900 else (i*W,0))) for i,f in enumerate(S)]; im.save('/tmp/top_k%d.png'%W); b.close()
    # izin verilmezse
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required','--deny-permission-prompts']); pg=sayfa(b,390,800); pg.evaluate("localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify({v:2,hik:1,lv:{},w:{},cur:{ada:0,st:'e'}}))"); pg.reload(); pg.wait_for_timeout(500); pg.click('#ana'); bekle(pg,"()=>document.querySelector('.mko')"); pg.click('.mko [data-m="1"]'); bekle(pg,"()=>document.querySelector('.pdg .hrf')"); print('izin yok →',pg.inner_text('#tost'),'|',yon(pg)); b.close()
for e in dict.fromkeys(errs): print(e)
