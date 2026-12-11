import subprocess, numpy as np, re, sys, json, os
import sherpa_onnx
M='/home/claude/work/tts/sherpa-onnx-whisper-small.en'
_rec=None
def rec():
    global _rec
    if _rec is None:
        _rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M+'/small.en-encoder.onnx',decoder=M+'/small.en-decoder.onnx',tokens=M+'/small.en-tokens.txt',num_threads=2,language='en',task='transcribe')
    return _rec
def load(path, sr=16000):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,dtype=np.float32)
def transcribe_samples(x, sr=16000):
    r=rec(); s=r.create_stream(); s.accept_waveform(sr,x); r.decode_stream(s); return s.result.text.strip()
def transcribe(path):
    return transcribe_samples(load(path))
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def num(n):
    n=int(n)
    if n<20: return ONES[n]
    if n<100: return TENS[n//10]+('' if n%10==0 else ' '+ONES[n%10])
    if n<1000: return ONES[n//100]+' hundred'+('' if n%100==0 else ' '+num(n%100))
    return str(n)
ALIAS={'turkey':'turkiye','turkiya':'turkiye','turkia':'turkiye','okay':'ok','alright':'all right','wi fi':'wifi','wi-fi':'wifi','mr':'mister','mrs':'missus','misses':'missus','ms':'miss','miz':'miss','mizz':'miss','dr':'doctor','st':'street'}
def norm(t):
    t=t.lower().replace('’',"'").replace('ü','u').replace('İ','i').replace('ı','i')
    import unicodedata
    t=''.join(c for c in unicodedata.normalize('NFD',t) if unicodedata.category(c)!='Mn')
    t=re.sub(r'\$\s*(\d+)',lambda m:m.group(1)+(' dollar ' if m.group(1)=='1' else ' dollars '),t)
    t=re.sub(r'€\s*(\d+)',lambda m:m.group(1)+(' euro ' if m.group(1)=='1' else ' euros '),t)
    t=re.sub(r'(\d+)\s*€',lambda m:m.group(1)+(' euro ' if m.group(1)=='1' else ' euros '),t)
    t=re.sub(r'(\d+)',lambda m:' '+num(m.group(1))+' ',t)
    t=t.replace('-',' ')
    t=re.sub(r"[^a-z0-9' ]",' ',t)
    t=t.replace("'",'')
    w=[ALIAS.get(x,x) for x in t.split()]
    return ' '.join(w)
if __name__=='__main__':
    for p in sys.argv[1:]: print(p, '=>', transcribe(p))
