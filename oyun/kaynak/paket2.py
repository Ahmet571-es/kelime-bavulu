import sys,json,os,re,base64,shutil,io
sys.path.insert(0,'/home/claude/work')
from PIL import Image
from kelimeler import ADALAR
from kalan import K
from birlestir import ADA2,f
import importlib.util
R='/home/claude/ahmet571-es/kelime-bavulu/'; O='/home/claude/oyun/'; H='/home/claude/work/ham/'
s=importlib.util.spec_from_file_location('m',R+'kaynak/icerik/bonus.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m); K={**K,**m.BK}
am=json.load(open(R+'kaynak/audiomap.json')); ok={x['kelime']:x for x in json.load(open(R+'veri/okunus.json'))}
for x in json.load(open('/home/claude/work/ok50.json')): ok[x['kelime']]=x
# ---- elle çizilen resimler
B7='/home/claude/npm/node_modules/@fontsource/baloo-2/files/baloo-2-'
FF=''.join(f"@font-face{{font-family:B;font-weight:800;src:url(file://{B7}{x}-800-normal.woff2);unicode-range:{r}}}" for x,r in (('latin','U+0-FF,U+131'),('latin-ext','U+100-130,U+132-24F')))
AY='Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara'.split(); AR=['#5aa9e6','#7ab8e8','#7cc36a','#f28fb0','#8bc34a','#ffb534','#ff9130','#f0742f','#c98a3c','#c96f2e','#8d8fa8','#4f8fd0']; GR=dict(zip('Pzt Sal Çar Per Cum Cmt Paz'.split(),['#ff6b5e','#f58a16','#e8b400','#33b35a','#1f9ea8','#2f84e6','#8d5be2']))
def takvim(t):
    c=AR[AY.index(t)] if t in AY else GR[t]
    return f'<svg viewBox="0 0 256 256" xmlns="http://www.w3.org/2000/svg"><style>{FF}</style><rect x="22" y="42" width="212" height="196" rx="30" fill="#cfd5e6"/><rect x="22" y="34" width="212" height="196" rx="30" fill="#fff"/><path d="M22 64c0-17 13-30 30-30h152c17 0 30 13 30 30v32H22z" fill="{c}"/><path d="M72 16v36M184 16v36" stroke="#56607c" stroke-width="13" stroke-linecap="round"/><text x="128" y="196" text-anchor="middle" font-family="B" font-weight="800" font-size="100" fill="{c}">{t}</text></svg>'
def sayi(t):
    c=['#ff6b5e','#2f8cf0','#33b35a','#f39a1d','#a066e6','#ef5fa0','#17a7a7','#e2572b','#4d6be0','#c9447a'][sum(map(ord,t))%10]; z={1:200,2:176,3:128,4:104}[len(t)]
    return f'<svg viewBox="0 0 256 256" xmlns="http://www.w3.org/2000/svg"><style>{FF}</style><text x="126" y="{128+z*.34}" text-anchor="middle" font-family="B" font-weight="800" font-size="{z}" fill="{c}" stroke="#fff" stroke-width="12" paint-order="stroke" letter-spacing="-5">{t}</text></svg>'
KU='<path d="M52 128h152l-10 92c-1 8-8 12-14 12H76c-7 0-13-5-14-12z" fill="#e0a35c"/><path d="M128 128h76l-10 92c-1 8-8 12-14 12h-52z" fill="#c78640"/><path d="M44 116h168v22H44z" fill="#f0bd7c"/>'
def top(x,y,r=34): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ee4438"/><circle cx="{x-r*.35}" cy="{y-r*.35}" r="{r*.28}" fill="#fff" opacity=".7"/>'
OK=lambda d:f'<path d="{d}" stroke="#2f84e6" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
KO={'in':'<path d="M60 120h136v20H60z" fill="#8a5a2b"/>'+top(128,112)+'<path d="M52 128h152l-10 92c-1 8-8 12-14 12H76c-7 0-13-5-14-12z" fill="#e0a35c"/><path d="M128 128h76l-10 92c-1 8-8 12-14 12h-52z" fill="#c78640"/>',
 'on':KU+top(128,82),'under':'<g transform="translate(0,-70)">'+KU+'</g>'+top(128,204),
 'between':'<g transform="translate(-22,70) scale(.62)">'+KU+'</g><g transform="translate(120,70) scale(.62)">'+KU+'</g>'+top(128,182,28),
 'over':KU+top(216,64,26)+OK('M30 92C60 10 150 4 190 40M190 40l-34-4M190 40l2-34'),'into':KU+top(48,52,28)+OK('M92 46c30 0 40 22 38 56M130 104l-22-22M130 104l24-20'),
 'through':'<path d="M84 44h88c22 0 34 14 34 40v148H50V84c0-26 12-40 34-40z" fill="#c78640"/><path d="M92 74h72c10 0 16 8 16 20v138H76V94c0-12 6-20 16-20z" fill="#5a3a20"/>'+top(46,170,28)+OK('M86 170h140M226 170l-28-24M226 170l-28 24'),
 'up':top(128,196)+OK('M128 142V34M128 34l-40 42M128 34l40 42'),'down':top(128,60)+OK('M128 114v108M128 222l-40-42M128 222l40-42'),
 'at':'<ellipse cx="128" cy="214" rx="86" ry="22" fill="#7cc36a"/><path d="M128 24c42 0 70 30 70 68 0 48-54 78-70 122-16-44-70-74-70-122 0-38 28-68 70-68z" fill="#ee4438"/><circle cx="128" cy="92" r="28" fill="#fff"/>'}
SV={}
for a in ADA2:
    for w,t,e,b in a[3]:
        if e[0]=='@': SV[w]=takvim(e[1:])
        elif e[0]=='=': SV[w]=sayi(e[1:])
        elif e[0]=='#': SV[w]='<svg viewBox="0 0 256 256" xmlns="http://www.w3.org/2000/svg">'+KO[e[1:]]+'</svg>'
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':256,'height':256})
    for k,v in SV.items():
        open('/tmp/x.html','w').write('<meta charset=utf8><body style="margin:0;background:transparent">'+v.replace('<svg ','<svg width="256" height="256" ',1)); pg.goto('file:///tmp/x.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(40); pg.screenshot(path='/tmp/x.png',omit_background=True)
        Image.open('/tmp/x.png').save(H+'i/%s.webp'%k,quality=88,method=6)
    # soyut kelimelerin çerçevesi: konuşma balonu
    open('/tmp/x.html','w').write('<body style="margin:0;background:transparent"><svg width="256" height="256" viewBox="0 0 256 256" xmlns="http://www.w3.org/2000/svg"><path d="M52 16h152c26 0 44 18 44 44v92c0 26-18 44-44 44h-60l-44 46 2-46H52c-26 0-44-18-44-44V60c0-26 18-44 44-44z" fill="#b9aedb"/><path d="M52 10h152c26 0 44 18 44 44v90c0 26-18 44-44 44h-60l-42 44 2-44H52c-26 0-44-18-44-44V54c0-26 18-44 44-44z" fill="#fff"/></svg>'); pg.goto('file:///tmp/x.html'); pg.screenshot(path='/tmp/bal.png',omit_background=True); br.close()
bal=Image.open('/tmp/bal.png').convert('RGBA')
for a in ADA2:
    for w,t,e,b in a[3]:
        if e[0] in '@=#': continue
        im=Image.open(f(re.sub(r'(?<=.)2$','',e))).convert('RGBA')
        if b: q=bal.copy(); q.alpha_composite(im.resize((146,146),Image.LANCZOS),(55,26)); q.save(H+'i/%s.webp'%w,quality=86,method=6)
        else: shutil.copy(f(re.sub(r'(?<=.)2$','',e)),H+'i/%s.webp'%w)
        shutil.copy(R+'a/%d.mp3'%am['w:%s:f'%w],H+'s/%s.mp3'%w)
    for w,*_ in a[3]: shutil.copy(R+'a/%d.mp3'%am['w:%s:f'%w],H+'s/%s.mp3'%w)
# ---- veriler ve paketler
b64=lambda p: base64.b64encode(open(p,'rb').read()).decode()
okl={k.lower():v for k,v in ok.items()}
def okun(w):
    o=ok.get(w) or okl[w.lower()]; h=o['heceler']; v=o.get('vurgu'); return '·'.join(x.replace('i','İ').replace('ı','I').upper() if i==v and len(h)>1 else x for i,x in enumerate(h))
out=[]; tum=[(a[0],a[1],a[2],[(w,t) for w,t,_ in a[3]]) for a in ADALAR]+[(a[0],a[1],a[2],[(w,t) for w,t,_,_ in a[3]]) for a in ADA2]
SEC={'October':1,'November':1,'December':1}
for i,(ad,ik,renk,ks) in enumerate(tum):
    L=[]; pa={}; pb={}
    for w,t in ks:
        r=[w,t,okun(w)]; pa[w]=[b64(H+'i/%s.webp'%w),b64(H+'s/%s.mp3'%w)]
        if i>=20:
            q=[re.search(r'\[(.+)\]',x[0]).group(1).lower() for x in K[w]['kal'][:2]]; ix=SEC.get(w,1 if q[0]!=w.lower() and q[-1]==w.lower() and w not in ('cost','kill') else 0); en,tr,yan=K[w]['kal'][ix][:3]; tr=re.sub(r'\s*\((garson sorar|bir şey için|yaklaşık 21 °C)\)','',tr); duz=en.replace('[','').replace(']',''); n=am.get('k:'+duz)
            assert n,duz; pb[w]=b64(R+'a/%d.mp3'%n); r+=[en,tr,list(yan)[:2]]
        L.append(r)
    json.dump(pa,open(O+'p/a%d.json'%(i+1),'w'),separators=(',',':'))
    if pb: json.dump(pb,open(O+'p/b%d.json'%(i+1),'w'),separators=(',',':'))
    shutil.copy(H+'i/%s.webp'%ik,O+'i/%s.webp'%ik); out.append((ad,ik,renk,L))
tw={k[0] for a in out for k in a[3]}
yak={w:sorted(x for x in tw if x!=w and (x in K.get(w,{}).get('kar',[]) or w in K.get(x,{}).get('kar',[]))) for w in tw}; yak={k:v for k,v in sorted(yak.items()) if v}
j=lambda x: json.dumps(x,ensure_ascii=False)
js='// %d ada, her adada 10 kelime: [İngilizce, Türkçe, okunuş] ve 21. adadan sonra [cümle, cümlenin Türkçesi, yanlış seçenekler]\nconst ADALAR = [\n'%len(out)+',\n'.join('  { ad: %s, ik: %s, renk: %s, k: [\n    %s ] }'%(j(a),j(b),j(c),',\n    '.join(j(k) for k in d)) for a,b,c,d in out)+'\n];\n// Türkçesi birbirine çok yakın kelimeler: aynı soruda yan yana gelmez\nconst YAKIN = '+j(yak)+';\n'
open(O+'kelimeler.js','w').write(js)
# ---- çıkartmalar
C=dict(zip('unicorn dragon rocket ufo trex dino panda fox owl penguin flamingo butterfly bee ladybug pizza donut lolipop guitar drum skate chute carousel castle rainbow'.split(),'🦄 🐲 🚀 🛸 🦖 🦕 🐼 🦊 🦉 🐧 🦩 🦋 🐝 🐞 🍕 🍩 🍭 🎸 🥁 🛹 🪂 🎠 🏰 🌈'.split()))
C2='koala:🐨:Koala tiger:🐯:Kaplan parrot:🦜:Papağan peacock:🦚:Tavus_kuşu whale:🐋:Mavi_balina shark:🦈:Köpek_balığı crab:🦀:Yengeç snail:🐌:Salyangoz hedgehog:🦔:Kirpi squirrel:🐿️:Sincap sloth:🦥:Tembel_hayvan camel:🐪:Deve zebra:🦓:Zebra robot:🤖:Robot astro:🧑‍🚀:Astronot planet:🪐:Gezegen comet:☄️:Kuyruklu_yıldız heli:🚁:Helikopter tractor:🚜:Traktör racecar:🏎️:Yarış_arabası train2:🚂:Buharlı_tren sail:🛶:Kano kite:🪁:Uçurtma yoyo:🪀:Yoyo puzzle:🧩:Yapboz magic:🪄:Sihirli_değnek trophy:🏆:Kupa medal:🏅:Madalya ice:🍦:Dondurma melon:🍉:Karpuz straw:🍓:Çilek popcorn:🍿:Patlamış_mısır cactus:🌵:Kaktüs clover:🍀:Yonca snowman:⛄:Kardan_adam ferris:🎡:Dönme_dolap mosque:🕌:Cami trumpet:🎺:Trompet'
ad2={}
for x in C2.split(' '):
    k,e,n=x.split(':'); C[k]=e; ad2[k]=n.replace('_',' ')
json.dump({'c_'+k:[b64(f(e))] for k,e in C.items()},open(O+'p/c.json','w'),separators=(',',':'))
shutil.copy(f('🏰'),O+'i/_kale.webp'); print('çıkartma',len(C)); json.dump(ad2,open('/tmp/ad2.json','w'),ensure_ascii=False)
import glob
print('ada',len(out),'kelime',len(tw),'paket KB: a',sum(map(os.path.getsize,glob.glob(O+'p/a*.json')))//1024,'b',sum(map(os.path.getsize,glob.glob(O+'p/b*.json')))//1024,'c',os.path.getsize(O+'p/c.json')//1024,'dosya',sum(len(x) for _,_,x in os.walk(O)))
S=74; L=[w for a in ADA2 for w,*_ in a[3]]; sh=Image.new('RGB',(S*28,S*15),(120,190,200))
for i,w in enumerate(L):
    q=Image.open(H+'i/%s.webp'%w).convert('RGBA').resize((S-6,S-6)); sh.paste(q,(i%28*S+3,i//28*S+3),q)
sh.save('/tmp/yeni.png')
