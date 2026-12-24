import numpy as np,onnxruntime as ort,kaldi_native_fbank as knf,sentencepiece as spm,soundfile as sf,soxr,functools
def oku(f):
    x,sr=sf.read(f,dtype='float32'); x=x if x.ndim==1 else x.mean(1); return soxr.resample(x,sr,16000) if sr!=16000 else x
def ozellik(x,once=.25,sonra=.7):
    r=np.random.RandomState(0); x=np.concatenate([np.zeros(int(16000*once)),x/(np.abs(x).max()+1e-6)*.5,np.zeros(int(16000*sonra))]).astype('float32')+r.randn(int(16000*once)+len(x)+int(16000*sonra)).astype('float32')*1e-4
    o=knf.FbankOptions(); o.frame_opts.dither=0; o.frame_opts.snip_edges=False; o.frame_opts.samp_freq=16000; o.mel_opts.num_bins=80; o.mel_opts.high_freq=-400
    f=knf.OnlineFbank(o); f.accept_waveform(16000,x.tolist()); f.input_finished(); return np.stack([f.get_frame(i) for i in range(f.num_frames_ready)]).astype('float32')
class Trans:
    def __init__(s,d,akis,ek=''):
        import glob
        g=lambda a:[f for f in glob.glob(f'{d}/{a}*.onnx') if ('int8' in f)==bool(ek)][0]; so=ort.SessionOptions(); so.intra_op_num_threads=1; so.log_severity_level=3
        s.e,s.d,s.j=[ort.InferenceSession(g(a),so) for a in('encoder','decoder','joiner')]; s.akis=akis; s.tok={l.split()[0]:int(l.split()[1]) for l in open(d+'/tokens.txt')}; s.itok={v:k for k,v in s.tok.items()}
        s.sp=None
        try: s.sp=spm.SentencePieceProcessor(d+'/bpe.model')
        except Exception: pass
        s.meta=s.e.get_modelmeta().custom_metadata_map; s.ctx=int(s.d.get_modelmeta().custom_metadata_map.get('context_size',2)); s.dc={}
        if akis: s.T=int(s.meta['T']); s.atla=int(s.meta['decode_chunk_len']); s.ilk={i.name:np.zeros([1 if isinstance(k,str) or k is None else k for k in i.shape],dtype=np.int64 if 'int64' in i.type else np.float32) for i in s.e.get_inputs()[1:]}
    def kod(s,x):
        F=ozellik(x)
        if not s.akis: return s.e.run(None,{s.e.get_inputs()[0].name:F[None],s.e.get_inputs()[1].name:np.array([len(F)],dtype=np.int64)})[0][0]
        F=np.concatenate([F,np.full((s.T,80),F[-5:].mean(),dtype='float32')]) if False else F
        d=dict(s.ilk); o=[]; ad=[i.name for i in s.e.get_inputs()]; i=0
        while i+s.T<=len(F):
            r=s.e.run(None,{ad[0]:F[None,i:i+s.T],**d}); o.append(r[0][0]); d=dict(zip(ad[1:],r[1:])); i+=s.atla
        return np.concatenate(o)
    def dek(s,p):
        p=tuple(p)[-s.ctx:]
        if p not in s.dc: s.dc[p]=s.d.run(None,{s.d.get_inputs()[0].name:np.array([p],dtype=np.int64)})[0][0]
        return s.dc[p]
    def parca(s,w): return s.sp.encode(w.upper(),out_type=int)
    def lp(s,E,D):   # E: T×C, D: U×C → T×U×V
        T,U=len(E),len(D); a=np.repeat(E,U,0); b=np.tile(D,(T,1)); l=s.j.run(None,{s.j.get_inputs()[0].name:a,s.j.get_inputs()[1].name:b})[0].reshape(T,U,-1); l=l-l.max(-1,keepdims=True); return l-np.log(np.exp(l).sum(-1,keepdims=True))
    def puan(s,E,ids):
        D=np.stack([s.dek([0]*s.ctx+list(ids[:u])) for u in range(len(ids)+1)]); L=s.lp(E,D); a=np.full(len(ids)+1,-1e30); a[0]=0      # çerçeve başına en çok bir parça
        for t in range(len(E)):
            y=a+L[t,:,0]; z=np.full_like(a,-1e30); z[1:]=a[:-1]+np.array([L[t,u,ids[u]] for u in range(len(ids))]); a=np.logaddexp(y,z)
        return a[-1]
    def serbest(s,E,isin=4):
        H={():0.0}
        for t in range(len(E)):
            hs=list(H); D=np.stack([s.dek([0]*s.ctx+list(h)) for h in hs]); L=s.lp(E[t:t+1],D)[0]; N={}
            for h,l in zip(hs,L):
                N[h]=np.logaddexp(N.get(h,-1e30),H[h]+l[0])
                for k in np.argpartition(-l,6)[:6]:
                    if k not in(0,1,2): q=h+(int(k),); N[q]=np.logaddexp(N.get(q,-1e30),H[h]+l[k])
            H=dict(sorted(N.items(),key=lambda a:-a[1])[:isin])
        b=max(H,key=H.get); return ''.join(s.itok[i] for i in b).replace('▁',' ').strip(),H[b]
