from t3 import *; bas(); import t3; from an import oz
r=random.Random(2); n=0; import collections; k=collections.Counter()
for f in sorted(glob.glob('gercek/zemin_*.wav')):
    x=oku(f)
    for _ in range(10):
        i=r.randrange(0,len(x)-24000)
        for c in (1,1.14):
            y=soxr.resample(x[i:i+24000],16000,int(16000*c)) ; E=t3.M.kod(y); s=t3.M.serbest(E); b=t3.M.puan(E,[])
            for w in r.sample(G,10):
                A=[w]+r.sample(G,14); P={v:[t3.M.puan(E,t3.M.parca(y)) for y in yaz(v)] for v in A}; o=oz(P,b,s,[],w,A); n+=1
                for q in (0,-2,-3,-4,-6):
                    for g in (0,1): k[q,g]+=o[2]>(-4 if g else -2) and o[0]>(-11 if g else -9) and (o[1]>q if s[0]=='' else o[1]>q-3)
print(n,{a:round(100*b/n,1) for a,b in sorted(k.items())})
