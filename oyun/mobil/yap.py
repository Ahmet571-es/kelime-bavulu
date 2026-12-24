# Bavi ve Unutkan — Android paketi. Kullanım: python3 yap.py [deneme]   ("deneme" = hata ayıklanabilir kopya, dağıtılmaz)
import os,re,shutil,subprocess,sys,zipfile,glob
JH=os.path.dirname(os.path.dirname(os.path.realpath(shutil.which('javac')))); B='/home/claude/mobil'; O='/home/claude/oyun'; A=B+'/arac'; os.chdir(B)
SURUM_NO,SURUM='2','1.1'; deneme='deneme' in sys.argv; T='/tmp/apk'+('d' if deneme else ''); shutil.rmtree(T,ignore_errors=True)
def r(*k,**e):
    p=subprocess.run(k,capture_output=True,text=True,**e); c='\n'.join(l for l in (p.stdout+p.stderr).splitlines() if not l.startswith('Picked up'))
    if p.returncode: sys.exit(' '.join(map(str,k[:4]))+'\n'+c[-4000:])
    return c
W=T+'/assets/www'; os.makedirs(W); [shutil.copy(O+'/'+f,W) for f in ('kelimeler.js','cizim.js','kulak.js','oyun.js')]; [shutil.copytree(O+'/'+d,W+'/'+d) for d in 'fips']; [shutil.copy(f,W) for f in ('uyg.js','uyg.css')]
s=open(O+'/index.html').read()
o=open(W+'/oyun.js').read(); e='Telefon değişirse ya da tarayıcı temizlenirse kaybolmasın diye'; assert o.count(e)==1; open(W+'/oyun.js','w').write(o.replace(e,'Telefon değişirse ya da uygulama silinirse kaybolmasın diye'))
def d(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
d('<!--SITE-->\n',''); s,n=re.subn(r'<meta name="claude:[^>]*>\n','',s); print('çıkarılan meta',n)
d('content="width=device-width, initial-scale=1"','content="width=device-width, initial-scale=1, viewport-fit=cover, user-scalable=no"')
d('<script src="kelimeler.js"></script>','<link rel="stylesheet" href="uyg.css">\n<script src="uyg.js"></script>\n<script src="kelimeler.js"></script>'); open(W+'/index.html','w').write(s)
a2=A+'/a2/aapt2'; aj=A+'/android-all.jar'; os.makedirs(T+'/k'); r(a2,'compile','--dir','res','-o',T+'/res.zip')
man=open('AndroidManifest.xml').read()
if deneme: man=man.replace('android:hasCode="true"','android:hasCode="true" android:debuggable="true"')
open(T+'/AndroidManifest.xml','w').write(man)
print(r(a2,'link','-o',T+'/ham.apk','-I',aj,'--manifest',T+'/AndroidManifest.xml','--java',T+'/gen','-A',T+'/assets','--min-sdk-version','26','--target-sdk-version','36','--version-code',SURUM_NO,'--version-name',SURUM,T+'/res.zip'))
print(r('javac','--release','8','-Xlint:-options','-cp',aj,'-d',T+'/k',*glob.glob('src/**/*.java',recursive=True),*glob.glob(T+'/gen/**/*.java',recursive=True)))
os.makedirs(T+'/dex'); print(r('java','-cp',A+'/r8.jar','com.android.tools.r8.D8','--release','--min-api','26','--lib',aj,'--lib',JH,'--output',T+'/dex',*glob.glob(T+'/k/**/*.class',recursive=True)))
with zipfile.ZipFile(T+'/ham.apk','a') as z: z.write(T+'/dex/classes.dex','classes.dex',zipfile.ZIP_DEFLATED)
c=B+'/cikti/'+('deneme.apk' if deneme else 'Bavi ve Unutkan.apk'); print(r('java','-cp',A+'/apksig.jar','imza/Imzala.java','gizli/anahtar.p12','gizli/sifre.txt',T+'/ham.apk',c)); print(c,round(os.path.getsize(c)/1e6,1),'MB')
