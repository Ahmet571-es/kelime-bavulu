from dene import *
from PIL import Image
import re
ciz=open('/home/claude/oyun/cizim.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':630}); pg.goto('http://127.0.0.1:%d/index.html'%PORT); pg.wait_for_timeout(400)
    pg.evaluate("""()=>{document.body.innerHTML=`<style>.unut .agiz2{opacity:1}.unut .agiz1{opacity:0}</style><div style="position:absolute;inset:0;background:linear-gradient(#ffb36b,#ffd98f 58%,#ffeab8)"></div>
    <svg viewBox="0 0 1200 630" style="position:absolute;inset:0"><circle cx="820" cy="470" r="210" fill="#fff3c9" opacity=".55"/><circle cx="820" cy="470" r="150" fill="#fffbe6"/><path d="M0 430c200-90 380-70 600-20s380 40 600-30v300H0z" fill="#f59a63" opacity=".5"/><path d="M0 490c240-60 420-50 640-10s340 20 560-30v230H0z" fill="#e67c56" opacity=".7"/><path d="M0 530h1200v100H0z" fill="#1593a3"/><path d="M80 580q18-14 36 0t36 0M420 600q18-14 36 0t36 0M1010 578q18-14 36 0t36 0" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".4"/></svg>
    <div style="position:absolute;left:64px;top:60px;width:620px"><div style="font-weight:800;font-size:112px;line-height:.92">Bavi ve Unutkan</div><div style="font-weight:800;font-size:44px;line-height:1.12;margin-top:26px">620 İngilizce kelimeyi<br>oynayarak ezberle</div></div>
    <div style="position:absolute;right:462px;bottom:26px;width:240px">${bavi('ac',{})}</div><div style="position:absolute;right:26px;top:40px;width:430px">${unutkan('gul')}</div>
    <img src="i/cat.webp" style="position:absolute;right:150px;bottom:60px;width:130px"><img src="i/three.webp" style="position:absolute;right:30px;bottom:110px;width:130px"><img src="i/cake.webp" style="position:absolute;right:60px;bottom:14px;width:110px">`}"""); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/kapak.png'); Image.open('/tmp/kapak.png').convert('RGB').save('site/kapak.jpg',quality=88)
    pg.set_viewport_size({'width':512,'height':512}); pg.evaluate("()=>{document.body.innerHTML=`<div style='position:absolute;inset:0;background:linear-gradient(#ffc27a,#ff9d5c)'></div><div style='position:absolute;left:106px;top:74px;width:300px'>${bavi('',{})}</div>`}"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/ic.png'); im=Image.open('/tmp/ic.png').convert('RGB')
    im.save('site/icon-512.png'); im.resize((192,192),Image.LANCZOS).save('site/icon-192.png'); im.resize((180,180),Image.LANCZOS).save('site/apple-touch-icon.png'); b.close()
