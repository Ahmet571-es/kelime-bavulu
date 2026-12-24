import sys,glob,importlib.util
sys.path.insert(0,'/home/claude/work')
from kelimeler import ADALAR
var={w for a in ADALAR for w,_,_ in a[3]}
K={}
R='/home/claude/ahmet571-es/kelime-bavulu/kaynak/icerik/'
for f in sorted(glob.glob(R+'gun*.py'))+[R+'bonus.py']:
    s=importlib.util.spec_from_file_location('m',f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    for k,v in getattr(m,'K',{}).items(): K[k]=v
if __name__=='__main__':
    n=0
    for k,v in K.items():
        if k in var: continue
        n+=1; kal=v.get('kal') or []
        print(k,'|',v['tr'],'|',kal[0][0]+' = '+kal[0][1] if kal else '-','|',','.join(v.get('kar',[])))
    print(n,len(K))
