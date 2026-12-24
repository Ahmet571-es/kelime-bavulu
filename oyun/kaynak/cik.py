import json,base64,os,shutil
A='/home/claude/npm/node_modules/@lobehub/fluent-emoji-3d/assets/'; O='/home/claude/oyun/'; have=set(f[:-5] for f in os.listdir(A))
def f(e):
    c='-'.join('%04x'%ord(x) for x in e)
    return next(A+v+'.webp' for v in (c,c.replace('-fe0f',''),c+'-fe0f') if v in have)
C=dict(zip('unicorn dragon rocket ufo trex dino panda fox owl penguin flamingo butterfly bee ladybug pizza donut lolipop guitar drum skate chute carousel castle rainbow'.split(),'🦄 🐲 🚀 🛸 🦖 🦕 🐼 🦊 🦉 🐧 🦩 🦋 🐝 🐞 🍕 🍩 🍭 🎸 🥁 🛹 🪂 🎠 🏰 🌈'.split()))
json.dump({'c_'+k:[base64.b64encode(open(f(e),'rb').read()).decode()] for k,e in C.items()},open(O+'p/c.json','w'),separators=(',',':'))
shutil.copy('/home/claude/work/ham/i/_gift.webp',O+'i/_gift.webp'); shutil.copy(f('🌻'),O+'i/_d7.webp'); print(len(C),os.path.getsize(O+'p/c.json')//1024)
