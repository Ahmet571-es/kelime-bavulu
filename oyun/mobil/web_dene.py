# Paketin içindeki dosyaları gerçek adresiyle, internetsiz ve sahte telefon köprüsüyle açar.
import sys,zipfile,json; sys.path.insert(0,'/home/claude/work')
from playwright.sync_api import sync_playwright
Z=zipfile.ZipFile('cikti/Bavi ve Unutkan.apk'); AD=set(Z.namelist()); TUR=dict(html='text/html',js='text/javascript',css='text/css',json='application/json',webp='image/webp',woff2='font/woff2',bin='application/octet-stream'); hata=[]; yok=[]
def ver(r):
    u=r.request.url; p=u.split('appassets.androidplatform.net',1)
    if len(p)<2: yok.append('DIŞ '+u); return r.abort()
    y='assets/www'+p[1].split('?')[0]
    if y not in AD: yok.append(y); return r.fulfill(status=404)
    r.fulfill(status=200,body=Z.read(y),headers={'content-type':TUR[y.rsplit('.',1)[1]],'cache-control':'no-store'})
KOP="""window.__p=window.name.startsWith('K')?window.name.slice(1):'';window.Telefon={kaydet:s=>{window.name='K'+s},oku:()=>window.name.startsWith('K')?window.name.slice(1):'',kenar:()=>'%d,%d',kopyala:s=>{window.__kop=s}}"""
def ac(b,w,h,ust=0,alt=0):
    c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5,has_touch=True,is_mobile=True,user_agent='Mozilla/5.0 (Linux; Android 16; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/140.0 Mobile Safari/537.36'); c.route('**/*',ver); c.add_init_script(KOP%(ust,alt)); g=c.new_page(); g.on('pageerror',lambda e:hata.append(str(e))); g.on('console',lambda m:m.type in('error','warning') and hata.append(m.text)); g.goto('https://appassets.androidplatform.net/index.html'); g.wait_for_timeout(700); return g
if __name__=='__main__':
    from PIL import Image
    sys.path.insert(0,'/home/claude/work'); from mikses import yazdir; yazdir('cat','/tmp/mik_apk.wav'); S=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-audio-capture=/tmp/mik_apk.wav']); g=ac(b,390,844,44,0)
        def c(): g.wait_for_timeout(450); f='/tmp/w%d.png'%len(S); g.screenshot(path=f); S.append(f)
        G="!!(window.geri&&geri())"
        c(); print('harita geri →',g.evaluate(G)); g.click('#ana'); c(); print('hikâyede geri →',g.evaluate(G)); [ (g.click('#hik button'),g.wait_for_timeout(300)) for _ in range(3)]; g.wait_for_timeout(900); c()
        g.click('.mko [data-m="1"]'); g.wait_for_selector('.kk',timeout=20000); g.wait_for_selector('.mkb'); q=g.inner_text('.kk .en'); yazdir(q,'/tmp/mik_apk.wav'); g.click('.mkb'); g.wait_for_function("document.querySelector('.yonerge').textContent!='Dinle, sonra sen söyle.'"); print('paketin içinden dinleme:',q,'→',g.inner_text('.yonerge')); g.wait_for_timeout(500); c(); print('oyunda geri →',g.evaluate(G)); g.wait_for_timeout(500); print('harita açık',g.evaluate("!document.querySelector('#harita').hidden"),'|',g.inner_text('#ana').replace('\n',' '))
        g.click('#ayr'); c(); print('ayarlar:',g.inner_text('#penic').replace('\n',' | ')[:400]); g.click('#y2'); g.wait_for_timeout(300); print('kopya uzunluğu',g.evaluate("(window.__kop||'').length"),g.inner_text('#tost')); print('pencerede geri →',g.evaluate(G),g.evaluate("document.querySelector('#pen').hidden"))
        # kayıt köprüsü
        g.evaluate("""()=>{const w={},lv={},t=Math.floor((Date.now()+108e5)/864e5);for(let i=0;i<2;i++){lv[i]=3;ADALAR[i].k.forEach(k=>w[k[0]]={s:2,d:t+3})}localStorage.setItem('bavi-kelime-oyunu-1',JSON.stringify({v:2,hik:1,lv,w,para:33}))}"""); print('köprüye yazıldı',g.evaluate("JSON.parse(Telefon.oku()).para"))
        g.evaluate("Storage.prototype.clear.call(localStorage)"); g.goto('https://appassets.androidplatform.net/index.html'); g.wait_for_timeout(700); print('WebView verisi silinince geri geldi:',g.inner_text('#hud').replace('\n',' ')); c()
        g.click('#bavH'); g.wait_for_timeout(500); print('Bavi sorusunda geri →',g.evaluate(G),g.query_selector('#bavS') is None)
        # klavyesiz yatay tablet
        t=ac(b,1280,800); t.screenshot(path='/tmp/tab.png'); b.close()
    print('hata',hata,'eksik',yok); ims=[Image.open(f) for f in S]; W=sum(i.width for i in ims); o=Image.new('RGB',(W,ims[0].height)); x=0
    for i in ims: o.paste(i,(x,0)); x+=i.width
    o.save('/tmp/w.png')
