import json,random,soundfile as sf,soxr,numpy as np
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/work/tts/kokoro-v1.0.onnx','/home/claude/work/tts/voices-v1.0.bin'); K=[x[0] for a in json.load(open('kel.json'))['a'] for x in a['k']]; random.seed(5); W=random.sample(K,180)
for v,c in (('am_michael',1),('bf_emma',1),('af_bella',1.28)):
    for w in W:
        x,sr=k.create(w[0].upper()+w[1:]+'.',voice=v,speed=.85 if c>1 else .95,lang='en-us'); x=soxr.resample(x,sr,int(sr/c)) if c>1 else x; sf.write(f'koko/{v[:2]}_{w}.wav',x,sr)
