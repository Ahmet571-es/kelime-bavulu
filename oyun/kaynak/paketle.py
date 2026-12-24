# her adanın resim ve seslerini tek dosyada toplar: p/a1.json … {kelime: [resim, ses]} (base64)
import json,os,base64,shutil,sys
sys.path.insert(0,'/home/claude/work'); from kelimeler import ADALAR
O='/home/claude/oyun/'; K='/home/claude/work/ham/'
if not os.path.exists(K): os.makedirs(K); shutil.move(O+'i',K+'i'); shutil.move(O+'s',K+'s')
os.makedirs(O+'p',exist_ok=True); os.makedirs(O+'i',exist_ok=True); b=lambda p: base64.b64encode(open(p,'rb').read()).decode()
for i,a in enumerate(ADALAR): json.dump({w:[b(K+'i/%s.webp'%w),b(K+'s/%s.mp3'%w)] for w,_,_ in a[3]},open(O+'p/a%d.json'%(i+1),'w'),separators=(',',':'))
for n in [a[1] for a in ADALAR]+['bag','now']+[f[:-5] for f in os.listdir(K+'i') if f[0]=='_' or f[:-5] in 'h1 h2 h3 h4 h5 h6 g1 g2'.split()]: shutil.copy(K+'i/%s.webp'%n,O+'i/')
print(sum(len(f) for _,_,f in os.walk(O)),'dosya',[os.path.getsize(O+'p/a%d.json'%(i+1))//1024 for i in range(20)])
