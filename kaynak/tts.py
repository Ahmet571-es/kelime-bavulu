import numpy as np, subprocess, os, sys, json, re, tempfile
from kokoro_onnx import Kokoro
T='/home/claude/work/tts'
_k=None
def K():
    global _k
    if _k is None: _k=Kokoro(T+'/kokoro-v1.0.onnx',T+'/voices-v1.0.bin')
    return _k
def synth(text, voice='af_heart', speed=0.92, lang='en-us', phon=False):
    x,sr=K().create(text,voice=voice,speed=speed,lang=lang,is_phonemes=phon)
    return np.asarray(x,dtype=np.float32),sr
def trim(x, sr, thr=0.012):
    a=np.abs(x); idx=np.where(a>thr)[0]
    if len(idx)==0: return x
    s=max(0,idx[0]-int(0.02*sr)); e=min(len(x),idx[-1]+int(0.06*sr))
    y=x[s:e].copy()
    f=int(0.008*sr); y[:f]*=np.linspace(0,1,f); g=int(0.03*sr); y[-g:]*=np.linspace(1,0,g)
    return y
def pad(x, sr, pre=0.3, post=0.35):
    return np.concatenate([np.zeros(int(pre*sr),np.float32),x,np.zeros(int(post*sr),np.float32)])
def peaknorm(x, peak=0.89):
    m=np.max(np.abs(x)) or 1; return x*(peak/m)
def to16k(x, sr):
    import math
    n=int(len(x)*16000/sr); return np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x).astype(np.float32)
def save_mp3(x, sr, path):
    p=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-ar','24000','-ac','1','-c:a','libmp3lame','-b:a','48k',path],input=x.astype(np.float32).tobytes(),capture_output=True)
    if p.returncode: raise RuntimeError(p.stderr.decode())
