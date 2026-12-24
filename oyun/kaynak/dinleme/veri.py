import json,re,base64,random,os,subprocess,numpy as np,soundfile as sf,sys
sys.path.insert(0,'/home/claude/work')
js=open('/home/claude/oyun/kelimeler.js').read()
r=subprocess.run(['node','-e',js.replace("'use strict';",'')+";console.log(JSON.stringify({a:ADALAR.map(a=>({ad:a.ad,p:a.p,k:a.k.map(k=>k.slice(0,3))})),y:YAKIN}))"],capture_output=True,text=True); D=json.loads(r.stdout); json.dump(D,open('kel.json','w'),ensure_ascii=False)
K=[k for a in D['a'] for k in a['k']]; print(len(K),K[:3],[k[0] for k in K if re.search(r'[^A-Za-z]',k[0])])
os.makedirs('tr',exist_ok=True); os.makedirs('kendi',exist_ok=True); os.makedirs('koko',exist_ok=True)
for a in D['a']:
    P=json.load(open(f"/home/claude/oyun/p/a{a['p']}.json"))
    for k in a['k']: s=P[k[0]][1]; open(f'kendi/{k[0]}.mp3','wb').write(base64.b64decode(s.split(',')[-1]))
from piper import PiperVoice
v=PiperVoice.load('m/tr.onnx')
def kucuk(s): return s.replace('I','ı').replace('İ','i').lower()
def soyle(t,f):
    a=np.concatenate([c.audio_float_array for c in v.synthesize(t)]); sf.write(f,a,v.config.sample_rate)
for en,tr,ok in K:
    soyle(kucuk(ok).replace('·',''),f'tr/ok_{en}.wav'); soyle(re.sub(r'\(.*?\)','',tr).split(',')[0].split('/')[0].strip(),f'tr/an_{en}.wav')
print(len(os.listdir('tr')))
