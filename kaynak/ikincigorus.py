#!/usr/bin/env python3
"""İkinci görüş: kayıtları BAŞKA bir konuşma tanıma programıyla (Parakeet TDT 0.6b v2) yazıya döker (15 Aralık 2026).
gen.py her kaydı Whisper small.en ile denetliyor; aynı programın aynı yanlışı iki kez yapması mümkün. Bu araç yayınlanacak a/<numara>.mp3
dosyalarını farklı yapıda ikinci bir programa dinletir ve beklenen metinle ses.same() kuralıyla karşılaştırır.
Tek kelimelik kayıtlarda bu programlar zayıftır (eş sesliler: wear / where; rakam: "15"); farklı yazılan kelime kaydı hata demek değildir,
"bakılacaklar" listesidir. Kalıplarda farklı yazım ise ciddiye alınır.
Hazırlık (bir kez, ~630 MB):
  cd /home/claude/work/tts && curl -sSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2 | tar xj
Kullanım: python3 kaynak/ikincigorus.py <ilk numara> <son numara>      (ör. yeni sesler için 1801 1920; ~0,2 sn / kayıt)"""
import sys, os, json, subprocess
import numpy as np, sherpa_onnx
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ses
M = '/home/claude/work/tts/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8'
rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=M + '/encoder.int8.onnx', decoder=M + '/decoder.int8.onnx', joiner=M + '/joiner.int8.onnx',
                                                    tokens=M + '/tokens.txt', num_threads=2, sample_rate=16000, feature_dim=80, model_type='nemo_transducer')
def hear(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0; pad = np.zeros(4800, dtype=np.float32)
    s = rec.create_stream(); s.accept_waveform(16000, np.concatenate([pad, x, pad])); rec.decode_stream(s)
    return s.result.text.strip()
if __name__ == '__main__':
    C = json.load(open(HERE + '/clips.json'))['clips']
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    bad = {'k': [], 'w': []}; n = {'k': 0, 'w': 0}
    for i in range(lo, hi + 1):
        c = C.get(str(i))
        if not c or not os.path.exists(ROOT + '/a/%d.mp3' % i): continue
        got = hear(ROOT + '/a/%d.mp3' % i); n[c['kind']] += 1
        if not ses.same(got, c['text']): bad[c['kind']].append((i, c['voice'], c['text'], got))
    print('kalıp: %d kayıt, farklı yazılan %d' % (n['k'], len(bad['k'])))
    for b in bad['k']: print('   %d (%s) %s → %s' % b)
    print('kelime: %d kayıt, farklı yazılan %d (tek kelimede olağan; bakılacaklar)' % (n['w'], len(bad['w'])))
    for b in bad['w']: print('   %d (%s) %s → %s' % b)
