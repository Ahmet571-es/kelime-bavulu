import sys,json,time,os
sys.path.insert(0,'/home/claude/ahmet571-es/kelime-bavulu/kaynak')
import gen
gen.ROOT='/home/claude/work/new'
for x in json.load(open('/home/claude/work/ok80.json')): gen.OKU[x['kelime']]=x
rep={}
W=[x['kelime'] for x in json.load(open('/home/claude/work/ok80.json'))]
t=time.time()
for w in W:
    c=dict(text=w[0].upper()+w[1:]+'.',voice='f',kind='w',word=w,phon=[])
    r=gen.make(w,c,None); rep[w]=r
    print(w,r['ok'],r['phon_ok'],r.get('how'),r.get('got') or r.get('tried'),flush=True)
json.dump(rep,open('/home/claude/work/gen80.json','w'),ensure_ascii=False,indent=0,default=str)
print('SURE',round(time.time()-t))
