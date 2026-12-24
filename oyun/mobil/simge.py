# Bavi'nin saydam zeminli simgesi (uyarlanır simge: 432x432, içerik ortadaki 264'lük dairede kalır)
import sys; sys.path.insert(0,'/home/claude/work')
from dene import *
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':864,'height':864}); pg.goto('http://127.0.0.1:%d/index.html'%PORT); pg.wait_for_timeout(400)
    pg.evaluate("()=>{document.documentElement.style.background=document.body.style.background='transparent';document.body.innerHTML=`<div id=b style='position:absolute;left:212px;top:180px;width:440px'>${bavi('',{})}</div>`}"); pg.wait_for_timeout(300)
    pg.screenshot(path='/tmp/bv.png',omit_background=True); b.close()
im=Image.open('/tmp/bv.png').convert('RGBA'); k=im.crop(im.getbbox()); print(k.size)
o=min(238/k.height,250/k.width); k=k.resize((round(k.width*o),round(k.height*o)),Image.LANCZOS); t=Image.new('RGBA',(432,432)); t.paste(k,((432-k.width)//2,(432-k.height)//2)); t.save('res/drawable-xxxhdpi/bavi.png')
# önizleme: yuvarlak ve yuvarlatılmış kare maske
z=Image.new('RGBA',(432,432)); 
for y in range(432): z.paste((255,int(201-(201-148)*y/432),int(131-(131-80)*y/432),255),(0,y,432,y+1))
z.alpha_composite(t); z=z.crop((72,72,360,360)); from PIL import ImageDraw
s=Image.new('RGB',(640,320),'#dfe6ea')
for i,r in enumerate((144,64)):
    m=Image.new('L',(288*4,288*4)); ImageDraw.Draw(m).rounded_rectangle((0,0,288*4-1,288*4-1),r*4,fill=255); s.paste(z.convert('RGB'),(16+i*320,16),m.resize((288,288),Image.LANCZOS))
s.save('/tmp/simge.png')
