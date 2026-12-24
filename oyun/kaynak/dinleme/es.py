from an import *; import sys
def tablo(R0,kosullar):
    global R; import an; an.R=R0
    poz={t:np.array([oz(P,b,s,a,w,list(P)) for w,P,b,s,a in topla(t)]) for t in ['kendi','koko_am','koko_bf','koko_af','aksan','gercek']}
    neg={}
    for t in ['kendi','koko_am','koko_af','aksan']: neg['yan_'+t]=np.array([oz(P,b,s,a,h,list(P)) for w,P,b,s,a in topla(t) for h in a if h!=w and not ses(w,h)])
    neg['turkce']=np.array([oz(P,b,s,a,w,list(P)) for w,P,b,s,a in topla('anlam')])
    for r,f in kosullar:
        k=lambda A:((A[:,2]>r)&(A[:,0]>f)).mean(); print(f'rakip>{r} serbest>{f} | KABUL',{t:round(k(A)*100) for t,A in poz.items()},'| YANLIŞ KABUL',{t:round(k(A)*100,1) for t,A in neg.items()})
if __name__=='__main__': tablo(pickle.load(open('t3.pkl','rb')),[(0,-8),(-1,-8),(-2,-8),(-2,-10),(-3,-9),(-3,-12),(-4,-10),(-5,-12)])
