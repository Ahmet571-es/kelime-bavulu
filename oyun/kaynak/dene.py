import sys,threading,http.server,functools
from playwright.sync_api import sync_playwright
import os
PORT=8800+os.getpid()%900
H=functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='/home/claude/oyun')
srv=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
errs=[]
def sayfa(b,w,h,**k):
    c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=k.get('dsf',1),has_touch=True); pg=c.new_page()
    pg.on('pageerror',lambda e:errs.append('HATA '+str(e))); pg.on('console',lambda m:m.type=='error' and errs.append('KONSOL '+m.text)); pg.on('response',lambda r:r.status>=400 and errs.append('404 '+r.url))
    pg.goto('http://127.0.0.1:%d/index.html'%PORT); pg.wait_for_timeout(500); return pg
