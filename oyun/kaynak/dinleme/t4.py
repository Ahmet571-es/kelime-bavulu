import json,glob,os,pickle,random,sys,re; from multiprocessing import Pool; from mot import *; from sesk import yaz
D=json.load(open('kel.json')); AD=[[k[0] for k in a['k']] for a in D['a']]; G=[w for a in AD for w in a]; ADA={w:i for i,a in enumerate(AD) for w in a}; M=None
CAR=float(sys.argv[1])
def bas():
    global M; M=Trans('m/sherpa-onnx-kws-zipformer-gigaspeech-3.3M-2024-01-01',True,'int8')
def is_(q):
    tur,w,f=q; r=random.Random(f); x=oku(f); x=soxr.resample(x,16000,int(16000*CAR)); E=M.kod(x); ada=AD[ADA[w]] if w in ADA else []; A=list(dict.fromkeys([w]+ada+r.sample(G,14)))
    P={v:[M.puan(E,M.parca(y)) for y in yaz(v)] for v in A}; return tur,w,len(E),P,M.puan(E,[]),M.serbest(E),ada
if __name__=='__main__':
    r=random.Random(3); s=r.sample(G,220); Q=[('kendi',w,f'kendi/{w}.mp3') for w in r.sample(G,120)]+[('aksan',w,f'tr/ok_{w}.wav') for w in s]+[('anlam',w,f'tr/an_{w}.wav') for w in s]
    Q+=[('koko_'+os.path.basename(f)[:2],os.path.basename(f)[3:-4],f) for f in sorted(glob.glob('koko/*.wav'))]
    Q+=[('gercek',os.path.basename(f)[:-7],f) for f in sorted(glob.glob('gercek/*.wav')) if 'zemin' not in f and int(f[-6:-4])<=25]
    import time; t=time.time()
    with Pool(2,bas) as p: R=p.map(is_,Q,chunksize=8)
    pickle.dump(R,open('t4.pkl','wb')); print(len(R),time.time()-t)
