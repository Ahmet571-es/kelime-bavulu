import json,os,shutil,re
from PIL import Image
from kelimeler import ADALAR
A='/home/claude/npm/node_modules/@lobehub/fluent-emoji-3d/assets/'; O='/home/claude/oyun/'; R='/home/claude/ahmet571-es/kelime-bavulu/'
have=set(f[:-5] for f in os.listdir(A))
def f(e):
    c='-'.join('%04x'%ord(x) for x in e)
    for v in (c,c.replace('-fe0f',''),c+'-fe0f'):
        if v in have: return A+v+'.webp'
    raise SystemExit('yok '+e)
def koy(e,n): shutil.copy(f(e),O+'i/%s.webp'%n)
# --- elle çizilen resimler (SVG → webp)
def blob(c1,c2,c3,edge=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256"><defs><radialGradient id="g" cx=".36" cy=".28" r=".85"><stop offset="0" stop-color="{c1}"/><stop offset=".55" stop-color="{c2}"/><stop offset="1" stop-color="{c3}"/></radialGradient></defs>
<path {edge} fill="url(#g)" d="M126 18c26-6 40 16 62 20 26 5 46 18 46 44 0 18-8 26-4 46 5 24 2 48-20 58-18 8-28-2-44 14-6 6-4 34-20 36-17 2-16-24-28-32-16-10-34 8-56 0-26-10-26-36-32-58-5-20-20-34-12-58 7-22 30-18 48-32 18-14 32-33 60-38z"/>
<path fill="#fff" opacity=".55" d="M78 74c10-14 28-22 44-24 8-1 10 9 3 12-16 6-26 12-34 24-6 9-19-1-13-12z"/><circle cx="66" cy="104" r="7" fill="#fff" opacity=".5"/></svg>'''
REN={'red':('#ff7a6e','#e8262b','#a80f1e'),'blue':('#6fb3ff','#1f6fe5','#0c3f9e'),'green':('#86e07a','#27a844','#0f6e2e'),'yellow':('#fff27a','#ffd21f','#d99a00'),
 'white':('#ffffff','#fbfbff','#c9cfe0'),'black':('#6b6f7d','#22242c','#07080b'),'orange':('#ffc067','#ff8a14','#cc5600'),'pink':('#ffc3dd','#ff73b3','#d13d83')}
SV={}
for k,v in REN.items(): SV[k]=blob(*v,edge='stroke="#9aa3bb" stroke-width="4"' if k=='white' else '')
SAY=['one','two','three','four','five','six','seven','eight','nine','ten']; RC=['#ff6b5e','#2f8cf0','#33b35a','#f39a1d','#a066e6','#ef5fa0','#17a7a7','#e2572b','#4d6be0','#c9447a']
for i,k in enumerate(SAY):
    n=i+1; dots=''
    cols=5; rows=[min(5,n),max(0,n-5)]
    for r,cn in enumerate(rows):
        for c in range(cn): dots+=f'<circle cx="{128+(c-(cn-1)/2)*34}" cy="{194+r*32 if n>5 else 210}" r="12" fill="{RC[i]}"/><circle cx="{124+(c-(cn-1)/2)*34}" cy="{190+r*32 if n>5 else 206}" r="4" fill="#fff" opacity=".7"/>'
    SV[k]=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256"><style>@font-face{{font-family:B;src:url(file:///home/claude/npm/node_modules/@fontsource/baloo-2/files/baloo-2-latin-800-normal.woff2)}}</style>
<text x="128" y="{158 if n>5 else 172}" text-anchor="middle" font-family="B" font-weight="800" font-size="{170 if n>5 else 190}" fill="{RC[i]}" stroke="#fff" stroke-width="10" paint-order="stroke" letter-spacing="-6">{n}</text>{dots}</svg>'''
SV['table']='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256"><defs><linearGradient id="a" x2="0" y2="1"><stop stop-color="#e9a566"/><stop offset="1" stop-color="#c97d3f"/></linearGradient></defs>
<path fill="#8a4c22" d="M44 122h20l-6 104H42zM192 122h20l2 104h-16z"/><path fill="#6f3a18" d="M78 118h14l-2 74H78zM164 118h14v74h-12z"/><path fill="url(#a)" d="M56 72h144c6 0 10 3 13 8l24 34c5 7 0 14-8 14H27c-8 0-13-7-8-14l24-34c3-5 7-8 13-8z"/><path fill="#a9632f" d="M19 118c-3 14 0 22 10 22h198c10 0 13-8 10-22-2 6-5 8-10 8H29c-5 0-8-2-10-8z"/><path fill="#fff" opacity=".28" d="M62 82h90l-34 26H46z"/></svg>'''
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':256,'height':256})
    for k,s in SV.items():
        open('/tmp/x.html','w').write('<body style="margin:0;background:transparent">'+s.replace('<svg ','<svg width="256" height="256" ',1))
        pg.goto('file:///tmp/x.html'); pg.wait_for_timeout(60); pg.screenshot(path='/tmp/x.png',omit_background=True)
        Image.open('/tmp/x.png').save(O+'i/%s.webp'%k,quality=88,method=6)
    b.close()
def sol(im,a):
    r,g,bb,al=im.split(); return Image.merge('RGBA',(r,g,bb,al.point(lambda v:int(v*a))))
el=Image.open(f('🐘')).convert('RGBA'); an=Image.open(f('🐜')).convert('RGBA')
for k,e1,a1 in (('big',1,.0),('small',0,1)):
    im=Image.new('RGBA',(256,256)); 
    if k=='big':
        x=el.resize((226,226),Image.LANCZOS); im.alpha_composite(x,(0,4)); y=sol(an.resize((46,46),Image.LANCZOS),.45); im.alpha_composite(y,(208,206))
    else:
        from PIL import ImageDraw
        x=sol(el.resize((170,170),Image.LANCZOS),.28); im.alpha_composite(x,(0,20))
        d=ImageDraw.Draw(im); d.ellipse((150,150,250,250),fill=(255,214,74,255)); im.alpha_composite(an.resize((74,74),Image.LANCZOS),(163,163))
    im.save(O+'i/%s.webp'%k,quality=88,method=6)
ok={x['kelime']:x for x in json.load(open(R+'veri/okunus.json'))}
for x in json.load(open('ok50.json')): ok[x['kelime']]=x
am=json.load(open(R+'kaynak/audiomap.json')); yeni=0; out=[]; seen=set()
for ad,ik,renk,ks in ADALAR:
    L=[]
    assert len(ks)==10,ad
    for w,t,e in ks:
        assert w not in seen,w; seen.add(w)
        if e!='svg': koy('☀️' if e=='🌞2' else e,w)
        n=am.get('w:%s:f'%w)
        if n: shutil.copy(R+'a/%d.mp3'%n,O+'s/%s.mp3'%w)
        else:
            yeni+=1; s='/home/claude/work/new/a/%s.mp3'%w
            if os.path.exists(s): shutil.copy(s,O+'s/%s.mp3'%w)
            else: print('ses bekliyor',w)
        o=ok[w]; h=o['heceler']; v=o.get('vurgu')
        L.append([w,t,'·'.join(x.upper().replace('I','I') if i==v and len(h)>1 else x for i,x in enumerate(h))])
    out.append(dict(ad=ad,ik=ik,renk=renk,k=L))
def tr_up(s): return s
# Türkçe büyük harf düzeltmesi (i→İ, ı→I)
for a in out:
    for k in a['k']:
        w=k[0]; o=ok[w]; h=o['heceler']; v=o.get('vurgu')
        k[2]='·'.join(x.replace('i','İ').replace('ı','I').upper() if i==v and len(h)>1 else x for i,x in enumerate(h))
js='// 20 ada, her adada 10 kelime: [İngilizce, Türkçe, okunuş]\nconst ADALAR = [\n'+',\n'.join('  { ad: %s, ik: %s, renk: %s, k: [\n    %s ] }'%(json.dumps(a['ad'],ensure_ascii=False),json.dumps(a['ik']),json.dumps(a['renk']),',\n    '.join(json.dumps(k,ensure_ascii=False) for k in a['k'])) for a in out)+'\n];\n'
open(O+'kelimeler.js','w').write(js); print('kelime',len(seen),'yeni',yeni)
for e,n in (('🎩','h1'),('👑','h2'),('🧢','h3'),('👒','h4'),('🎓','h5'),('🕶️','g1'),('🥽','g2'),('🎀','h6'),('🪙','_coin'),('⭐','_star'),('🔥','_fire'),('🎁','_gift')): koy(e,n)
F='/home/claude/npm/node_modules/@fontsource/baloo-2/files/'
for w in (500,700,800):
    for s in ('latin','latin-ext'): shutil.copy(F+'baloo-2-%s-%d-normal.woff2'%(s,w),O+'f/%s-%d.woff2'%(s,w))
for i,e in enumerate('🐳 ⛵ 🐙 🐬 🐠 🐢 ⚓'.split()): koy(e,'_d%d'%i)
