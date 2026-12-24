import urllib.request,tarfile,io,collections,sys
u='https://storage.googleapis.com/download.tensorflow.org/data/speech_commands_v0.02.tar.gz'
say=collections.Counter(); kon=collections.defaultdict(set); t=tarfile.open(fileobj=urllib.request.urlopen(u),mode='r|gz'); n=0
for m in t:
    p=m.name.lstrip('./').split('/')
    if len(p)!=2 or not p[1].endswith('.wav'): continue
    w,f=p
    if w=='_background_noise_': open('gercek/zemin_'+f,'wb').write(t.extractfile(m).read()); continue
    s=f.split('_')[0]
    if say[w]>=60 or s in kon[w]: continue
    kon[w].add(s); say[w]+=1; open(f'gercek/{w}_{say[w]:02d}.wav','wb').write(t.extractfile(m).read())
print(dict(say))
