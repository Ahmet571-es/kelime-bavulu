from dene import *
import random,time
from PIL import Image
ARG=dict(a.split('=') for a in sys.argv[1:]); w,h=int(ARG.get('w',390)),int(ARG.get('h',800)); ada=int(ARG.get('ada',0)); hata=float(ARG.get('hata',.15)); ad=ARG.get('ad','x'); sese=ARG.get('ses','1'); mik=ARG.get('mik','0')=='1'; say_=dict(ses=0,yanlis=0)
if mik: from mikses import yazdir; yazdir('cat','/tmp/mik_%s.wav'%ad)
S=[]; gor=set(); gunluk=[]
OVER="""()=>{const o=[],W=innerWidth,H=innerHeight;document.querySelectorAll('#alan .hop,#alan .dgm,#alan .hrf,#alan .vg,#alan .kart,#alan .sec button,#alan .yonerge,#alan .ses,#alan h2,#alan .kc,#alan .eksik span,#alan .lalt .dgm,#alan .bk,#alan .ucs button,#alan .cbl,#alan .ctr,#alan .ctas button,#alan .csr span,#alan .cml,#alan .shn,#alan .mkb,#alan .mkl,#alan .mkk,#alan .kp,#alan .yuva span,#alan .tb').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.left<-1||r.right>W+1||r.bottom>H+1||r.top<0))o.push(e.className+' '+[r.left,r.top,r.right,r.bottom].map(Math.round))});document.querySelectorAll('#alan button,#alan b,#alan .en,#alan small').forEach(e=>{if(e.scrollWidth>e.clientWidth+2&&e.clientWidth&&getComputedStyle(e).display!='inline')o.push('metin taşıyor: '+e.textContent+' '+e.scrollWidth+'>'+e.clientWidth)});return o}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']+(['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-audio-capture=/tmp/mik_%s.wav'%ad] if mik else [])); pg=sayfa(b,w,h)
    pg.evaluate("""([ada,ses])=>{const w={},lv={},t=Math.floor((Date.now()+108e5)/864e5);for(let i=0;i<ada;i++){lv[i]=3;ADALAR[i].k.forEach(k=>w[k[0]]={s:2,d:t+3})};localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify({v:2,hik:1,lv,w,ses:ses=='1'}))}""",[ada,sese]); pg.reload(); pg.wait_for_timeout(500)
    def c(n):
        if n in gor: return
        gor.add(n); pg.wait_for_timeout(350); f='/tmp/z_%s_%d.png'%(ad,len(S)); pg.screenshot(path=f); S.append(f)
        for o in pg.evaluate(OVER): errs.append('%s: %s'%(n,o))
    c('harita'); pg.click('#ana'); t0=time.time(); say=0; son=None
    while time.time()-t0<int(ARG.get('sure',500)):
        pg.wait_for_timeout(60)
        q=pg.evaluate("()=>document.querySelector('#alan')?.dataset.soru")
        if pg.query_selector('.mko'):
            if pg.query_selector('.mko .dgm:not([disabled])'): c('mik-izin'); pg.evaluate("m=>document.querySelector('.mko [data-m=\"'+m+'\"]')?.click()",'1' if mik else '0'); pg.wait_for_timeout(120); (pg.query_selector('.cbk') and c('mik-inen'))
            continue
        if pg.query_selector('#s2'): c('sonuc'); break
        if pg.query_selector('.kutu'):
            c('sandik'); pg.evaluate("()=>document.querySelector('.kutu')?.click()"); pg.wait_for_timeout(120); continue
        if pg.query_selector('.cks'): c('cikartma'); pg.click('.sonuc .dgm'); pg.wait_for_timeout(300); continue
        if pg.query_selector('.sonuc'): c('giris'); continue
        if pg.query_selector('.cosku'): 
            if 'cosku' not in gor: gor.add('cosku'); f='/tmp/z_%s_%d.png'%(ad,len(S)); pg.screenshot(path=f); S.append(f)
        if pg.query_selector('.mkb'):
            if not pg.evaluate("()=>{const b=document.querySelector('.mkb');return b&&b.onclick&&!b.disabled&&!b.classList.contains('d')}"): continue
            yer='perde' if pg.query_selector('.prd') else 'tanis' if pg.query_selector('.kk') else 'ogret'; c('mik-'+yer); y=random.random()<hata; q=pg.evaluate("()=>document.querySelector('.kk .en')?.textContent||document.querySelector('#alan').dataset.soru"); k=pg.evaluate("q=>ADALAR.find(a=>a.k.some(k=>k[0]==q)).k.map(k=>k[0])",q); yazdir(random.choice([v for v in k if v!=q]) if y else q,'/tmp/mik_%s.wav'%ad); pg.click('.mkb'); pg.wait_for_timeout(700); c('mik-dinliyor-'+yer); say_['ses']+=1; say_['yanlis']+=y
            t1=time.time()
            while pg.evaluate("()=>{const b=document.querySelector('.mkb');return !!b&&(b.classList.contains('d')||b.disabled)}") and time.time()-t1<12: pg.wait_for_timeout(80)
            pg.wait_for_timeout(120); ys=pg.evaluate("()=>document.querySelector('.yonerge')?.textContent||''"); gunluk.append((yer,q,'YANLIŞ' if y else 'doğru',ys[:60])); (ys.startswith(('Bu değil','“','Tam','Cevap')) and c('mik-olmadi-'+yer)); continue
        if pg.query_selector('.pdg .hrf'):
            c('perde-harf'); pg.evaluate("""q=>{const n=document.querySelectorAll('.pdg .vg.dolu').length;const e=[...document.querySelectorAll('.pdg .hrf:not(.git)')].find(b=>b.dataset.c==q[n]);e&&e.click()}""",q); pg.wait_for_timeout(80); continue
        if pg.query_selector('.eksik .s'):
            c('yutulan'); y=random.random()<hata
            pg.evaluate("""([q,y])=>{const k=[...document.querySelectorAll('.eksik span')];const i=k.findIndex(e=>e.classList.contains('s'));const B=[...document.querySelectorAll('.hrf')].filter(b=>b.style.visibility!='hidden');const e=y&&B.length>1?B.find(b=>b.dataset.c!=q[i]):B.find(b=>b.dataset.c==q[i]);e&&e.click()}""",[q,y]); pg.wait_for_timeout(120); continue
        if pg.query_selector('.kapi'):
            y=random.random()<hata; c('kosu-ses' if pg.query_selector('.sor .ses') else 'kosu')
            if random.random()<.3: pg.wait_for_timeout(1500); c('kosu-yakin')
            pg.evaluate("""([q,y])=>{const B=[...document.querySelectorAll('.kapi')];const e=y?B.find(b=>b.dataset.w!=q):B.find(b=>b.dataset.w==q);e&&e.click()}""",[q,y]); pg.wait_for_timeout(1100); continue
        if pg.query_selector('.kyp .dgm:not([disabled])'): c('kayip1'); pg.click('.kyp .dgm'); pg.wait_for_timeout(380); c('kayip-ucus'); continue
        if pg.query_selector('.lst'):
            if pg.query_selector('.yuva .s'): c('liste-dinle')
            if not pg.query_selector('.izg.bek'):
                y=random.random()<hata; c('liste-dokun')
                pg.evaluate("""y=>{const a=document.querySelector('#alan').dataset.liste.split(',');const i=document.querySelectorAll('.yuva .d').length;const w=y?[...document.querySelectorAll('.lst .kc')].map(e=>e.dataset.w).find(x=>x!=a[i]):a[i];const e=document.querySelector('.lst .kc[data-w="'+w+'"]');e&&e.click()}""",y); pg.wait_for_timeout(200)
            continue
        if pg.query_selector('.kk'):
            if pg.query_selector('#kn:not([disabled])'): c('tanis'); pg.click('#kn'); pg.wait_for_timeout(300)
            continue
        if pg.query_selector('.prd'):
            if pg.query_selector('.pdg .dgm[data-c]'):
                pg.wait_for_timeout(450); c('perde-acik'); y=random.random()<hata; pg.evaluate("y=>document.querySelector('.pdg [data-c=\"'+(y?0:1)+'\"]')?.click()",y); pg.wait_for_timeout(250)
            elif pg.query_selector('.pdg .dgm:not([disabled])'): c('perde'); pg.evaluate("()=>document.querySelector('.pdg .dgm')?.click()")
            continue
        if pg.query_selector('.tpl'):
            if pg.query_selector('.kp'): c('topla-giris')
            if pg.query_selector('.tpl .sec button'):
                n=len(pg.query_selector_all('.tpl .yuva .d')); 
                if n==2: c('topla')
                y=random.random()<hata; pg.evaluate("""y=>{const a=document.querySelector('#alan').dataset.liste.split(',');const i=document.querySelectorAll('.tpl .yuva .d').length;const B=[...document.querySelectorAll('.tpl .sec button:not(.git)')];const e=y?B.find(b=>b.dataset.w!=a[i]):B.find(b=>b.dataset.w==a[i]);e&&e.click()}""",y); pg.wait_for_timeout(180)
            continue
        if pg.query_selector('.ucs button'):
            y=random.random()<hata; c('cumle')
            pg.evaluate("""([q,y])=>{const r=ADALAR.flatMap(a=>a.k).find(k=>k[0]==q)[3].match(/\\[(.+)\\]/)[1];const B=[...document.querySelectorAll('.ucs button')];if(!B[0].onclick)return;const e=y?B.find(b=>b.dataset.o!=r):B.find(b=>b.dataset.o==r);if(!e&&!y)console.error('doğru seçenek yok '+q);e&&e.click()}""",[q,y]); pg.wait_for_timeout(300); continue
        if pg.query_selector('.ckr'):
            if pg.query_selector('.csr .d'): c('cumlekur')
            y=random.random()<hata
            pg.evaluate("""([q,y])=>{const T=ADALAR.flatMap(a=>a.k).find(k=>k[0]==q)[3].replace(/[\\[\\]]/g,'').split(' ');const i=document.querySelectorAll('.csr .d').length;if(i>=T.length)return;const B=[...document.querySelectorAll('.ctas button:not(.git)')];const e=y?B.find(b=>b.dataset.t!=T[i]):B.find(b=>b.dataset.t==T[i]);if(!e&&!y)console.error('parça yok '+q);e&&e.click()}""",[q,y]); pg.wait_for_timeout(120); continue
        if pg.query_selector('.kart'):
            if 'hafiza' not in gor and pg.query_selector('.kart.acik'): c('hafiza')
            pg.evaluate("""()=>{const o=[...document.querySelectorAll('.kart:not(.tamam)')];const ac=o.filter(e=>e.classList.contains('acik'));if(ac.length>1)return;const kim=e=>e.querySelector('small')?Object.fromEntries(ADALAR.flatMap(a=>a.k.map(k=>[k[1],k[0]])))[e.querySelector('small').textContent]:e.querySelector('.on').textContent.trim();if(!ac.length){o[0]&&o[0].click()}else{const d=Math.random()<.8?o.find(e=>e!==ac[0]&&kim(e)==kim(ac[0])):o.find(e=>e!==ac[0]);d&&d.click()}}"""); pg.wait_for_timeout(250); continue
        yan=random.random()<hata
        if pg.query_selector('.balon'):
            c('balon-ses' if pg.query_selector('.sor .ses') else 'balon')
            pg.evaluate("""([q,y])=>{const B=[...document.querySelectorAll('.balon:not(.bos)')];const e=y?B.find(b=>b.dataset.w!=q):B.find(b=>b.dataset.w==q);e&&e.click()}""",[q,yan]); pg.wait_for_timeout(200)
            if yan: c('balon-yanlis')
            continue
        if pg.query_selector('.tabak'):
            c('besle'); pg.evaluate("""([q,y])=>{const B=[...document.querySelectorAll('.tabak')];const e=y?B.find(b=>b.dataset.w!=q):B.find(b=>b.dataset.w==q);e&&e.click()}""",[q,yan]); pg.wait_for_timeout(250)
            if yan: c('besle-yanlis')
            continue
        if pg.query_selector('.hrf'):
            tr=bool(pg.query_selector('.tren')); n=len(pg.query_selector_all('.vg.dolu')); 
            if n==1: c('tren' if tr else 'duello-harf')
            pg.evaluate("""([q,y])=>{const n=document.querySelectorAll('.vg.dolu').length;const B=[...document.querySelectorAll('.hrf:not(.git)')];const e=y?B.find(b=>b.dataset.c!=q[n]):B.find(b=>b.dataset.c==q[n]);e&&e.click()}""",[q,yan and random.random()<.5]); pg.wait_for_timeout(60); continue
        if pg.query_selector('.sec button'):
            c(('kopru' if pg.query_selector('.kop') else 'kayip2' if pg.query_selector('.kyp') else 'duello')+('-ses' if pg.query_selector('.sor .ses') else '')); pg.evaluate("""([q,y])=>{const B=[...document.querySelectorAll('.sec button')];const e=y?B.find(b=>b.dataset.w!=q):B.find(b=>b.dataset.w==q);e&&e.click()}""",[q,yan]); pg.wait_for_timeout(200); continue
        if pg.query_selector('.cv .dgm:not([disabled])'): c('ogret'); pg.click('.cv .dgm',timeout=1500) if True else 0; continue
    print('süre',round(time.time()-t0),'durum',pg.evaluate("()=>{const s=JSON.parse(localStorage.getItem('bavi-kelime-oyunu-1'));return JSON.stringify({lv:s.lv,cur:s.cur,n:Object.keys(s.w).length,para:s.para})}"))
    if pg.query_selector('#s2'): pg.click('#s2'); pg.wait_for_timeout(700); c('harita2')
    b.close()
for e in dict.fromkeys(errs): print(e)
print(list(gor))
im=Image.new('RGB',(w*min(6,len(S)),h*((len(S)+5)//6)),'white')
for i,f in enumerate(S): im.paste(Image.open(f),(i%6*w,i//6*h))
im.save('/tmp/top_%s.png'%ad)
if mik: print('söylenen',say_); print(*gunluk,sep='\n')
