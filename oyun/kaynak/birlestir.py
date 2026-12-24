import sys,re,os
sys.path.insert(0,'/home/claude/work')
from kelimeler import ADALAR
from kalan import K
A='/home/claude/npm/node_modules/@lobehub/fluent-emoji-3d/assets/'; have=set(f[:-5] for f in os.listdir(A))
def f(e):
    c='-'.join('%04x'%ord(x) for x in e)
    for v in (c,c.replace('-fe0f',''),c+'-fe0f'):
        if v in have: return A+v+'.webp'
ADA2=[]; 
for l in open('/home/claude/work/kelimeler2.txt',encoding='utf8').read().split('\n'):
    if not l.strip(): continue
    if l.startswith('# '): ad,ik,r=l[2:].split('|'); ADA2.append((ad,ik,r,[])); continue
    b=l[0]=='~'; w,t,e=l.lstrip('~').split('|')[:3]; ADA2[-1][3].append((w,t,e,b))
if __name__=='__main__':
    eski={w for a in ADALAR for w,_,_ in a[3]}; yeni=[x for a in ADA2 for x in a[3]]; Y=[x[0] for x in yeni]
    print('ada',len(ADA2),'kelime',len(Y),'tekrar',{w for w in Y if Y.count(w)>1},'eskiyle çakışan',set(Y)&eski)
    print('eksik',[k for k in K if k not in eski and k not in Y]); print('fazla',[w for w in Y if w not in K])
    print('10 olmayan',[(a[0],len(a[3])) for a in ADA2 if len(a[3])!=10])
    T=[t for a in ADALAR for _,t,_ in a[3]]+[x[1] for x in yeni]; print('aynı Türkçe',{t for t in T if T.count(t)>1})
    print('uzun',[t for t in T if len(t)>20])
    print('resim yok',[(x[0],x[2]) for x in yeni if x[2][0] not in '@#=' and not f(re.sub(r'(?<=.)2$','',x[2]))])
    from collections import Counter
    E=Counter(re.sub(r'(?<=.)2$','',x[2]) for x in yeni)+Counter(e.replace('2','') for a in ADALAR for _,_,e in a[3] if e!='svg'); print('tekrar eden resim',[(e,n) for e,n in E.items() if n>1])
