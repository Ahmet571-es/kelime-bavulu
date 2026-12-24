import sys,base64,glob,random,time,json,os; sys.path.insert(0,'/home/claude/work'); from dene import *; from mot import oku,ozellik; import numpy as np
D=json.load(open('kel.json')); AD=[[k[0] for k in a['k']] for a in D['a']]; ADA={w:a for a in AD for w in a}; G=list(ADA)
b64=lambda x:base64.b64encode(np.asarray(x,dtype='<f4').tobytes()).decode()
F="b=>new Float32Array(Uint8Array.from(atob(b),c=>c.charCodeAt(0)).buffer)"
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(); pg=c.new_page(); pg.on('console',lambda m:print('KONSOL',m.text[:300])); pg.goto('http://127.0.0.1:%d/kelimeler.js'%PORT); pg.set_content('<p>x'); pg.goto('http://127.0.0.1:%d/s/bos.html'%PORT) if 0 else None
    pg.goto('http://127.0.0.1:%d/index.html'%PORT); pg.add_script_tag(content=open('/home/claude/oyun/kulak.js').read().replace('const Kulak','window.Kulak')); t=time.time(); print('yüklendi',pg.evaluate("()=>Kulak.VAR+' '+isSecureContext"),pg.evaluate("()=>Kulak.yukle()"),round(time.time()-t,1),'sn')
    x=oku('kendi/monkey.mp3'); y=x[:16000]; a=ozellik(y,0,0); z=y/(abs(y).max()+1e-6)*.5
    js=pg.evaluate("async([b])=>{const f=%s;const r=await Kulak.sor({test:'fbank',x:f(b)});return [Array.from(r[0]),r[1]]}"%F,[b64(z)]); J=np.array(js[0]).reshape(js[1],80); print('fbank farkı',J.shape,a.shape,np.abs(J-a)[(a>-9)].max())
    r=random.Random(9); Q=[('gercek',w,f'gercek/{w}_{i:02d}.wav') for w in sorted({os.path.basename(f)[:-7] for f in glob.glob('gercek/*.wav') if 'zemin' not in f}) for i in (41,42,43) if w in ADA]+[('aksan',w,f'tr/ok_{w}.wav') for w in r.sample(G,60)]+[('cocuk',os.path.basename(f)[3:-4],f) for f in r.sample(sorted(glob.glob('koko/af*')),50)]+[('turkce',w,f'tr/an_{w}.wav') for w in r.sample(G,60)]
    import collections; K=collections.defaultdict(list); Y=collections.defaultdict(list); t=time.time(); n=0; orn=[]
    for tur,w,f in Q:
        x=b64(oku(f)); s=pg.evaluate("async([b,w,a])=>{const f=%s;return await Kulak.bak(f(b),w,a,0)}"%F,[x,w,ADA[w]]); K[tur].append(s['ok']); n+=1
        if tur!='turkce':
            y=r.choice([v for v in ADA[w] if v!=w]); s2=pg.evaluate("async([b,w,a])=>{const f=%s;return await Kulak.bak(f(b),w,a,0)}"%F,[x,y,ADA[w]]); Y[tur].append(s2['ok']); n+=1; orn.append((w,'istenen',y,'duydum',s2['duydum']))
    print({k:round(100*np.mean(v)) for k,v in K.items()},'yanlış kelimeyi kabul',{k:round(100*np.mean(v),1) for k,v in Y.items()},'ortalama süre',round((time.time()-t)/n*1000),'ms'); print(orn[:8]); b.close()
