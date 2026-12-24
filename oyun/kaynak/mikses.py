import sys,os,random,numpy as np,soundfile as sf,soxr
S='/home/claude/ses/'
def yazdir(w,f):
    a=[p for p in ([S+f'koko/{v}_{w}.wav' for v in('am','bf','af')]+[S+f'gercek/{w}_{i:02d}.wav' for i in range(1,8)]) if os.path.exists(p)] or [S+f'kendi/{w}.mp3']; x,r=sf.read(random.choice(a),dtype='float32'); x=soxr.resample(x,r,48000); x=x/abs(x).max()*random.uniform(.12,.6); x=np.concatenate([np.zeros(24000),x,np.zeros(48000*6)]).astype('f4'); x+=np.random.randn(len(x)).astype('f4')*.0012; sf.write(f+'.t.wav',x,48000,subtype='PCM_16'); os.replace(f+'.t.wav',f)
