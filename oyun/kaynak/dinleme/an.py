import pickle,numpy as np,collections,json; from sesk import yaz,E as ES
R=pickle.load(open('t3.pkl','rb')); 
def ses(a,b): return b.lower() in ES.get(a.lower(),())
def oz(P,bos,ser,ada,h,digs):    # hedef h için özellikler
    s=max(P[h]); r=[max(P[v]) for v in digs if v!=h and not ses(h,v)]; n=len(yaz(h)[0]); return s-ser[1], s-bos, s-max(r), n
def topla(tur):
    X=[]
    for t,w,T,P,bos,ser,ada in R:
        if t!=tur: continue
        X.append((w,P,bos,ser,ada))
    return X
if __name__=='__main__':
    for tur in ['kendi','koko_am','koko_bf','koko_af','aksan','gercek']:
        A=np.array([oz(P,b,s,a,w,list(P)) for w,P,b,s,a in topla(tur)]); print(tur,len(A),'serbest farkı yüzdelik',np.percentile(A[:,0],[2,5,10,25,50]).round(1),'| rakip farkı',np.percentile(A[:,2],[2,5,10,25,50]).round(1),'| ilk sıra',(A[:,2]>0).mean().round(3))
    # olumsuz: aynı kayda adadaki başka kelimenin hedef sayılması (en yakın olan) ve Türkçe karşılık
    for tur in ['kendi','koko_am','koko_af','aksan']:
        N=[]
        for w,P,b,s,a in topla(tur):
            for h in a:
                if h!=w and not ses(w,h): N.append(oz(P,b,s,a,h,list(P)))
        N=np.array(N); print('YANLIŞ KELİME',tur,len(N),'serbest',np.percentile(N[:,0],[50,75,90,95,98]).round(1),'rakip',np.percentile(N[:,2],[50,75,90,95,98]).round(1))
    A=np.array([oz(P,b,s,a,w,list(P)) for w,P,b,s,a in topla('anlam')]); print('TÜRKÇESİNİ SÖYLEDİ','serbest',np.percentile(A[:,0],[50,75,90,95,98]).round(1),'rakip',np.percentile(A[:,2],[50,75,90,95,98]).round(1))
