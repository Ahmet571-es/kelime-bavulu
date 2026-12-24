# eşsesliler ve Türk ağzına hoşgörü: hedef kelimenin kabul edilen yazılışları
import re
ES="by buy bye|to two too|see sea|be bee|hour our|I eye|no know|right write|one won|for four|eight ate|meet meat|hi high|wear where|their there|son sun|week weak|red read|blue blew|hear here|whole hole|flower flour|plane plain|piece peace|mail male|sale sail|way weigh|whether weather|new knew|night knight|wait weight|would wood|hey hay|or oar|road rode|nose knows|cheap cheep|bread bred|dear deer|break brake|steal steel|tail tale|pair pear|bear bare|great grate|check cheque|gray grey|okay ok|you u|are r|why y|tea t|sorry sory|mum mom|cookie cooky|T-shirt tshirt|some sum|in inn|not knot|through threw|wrong rong|half haf|weekend week-end|butter buter|passed past|allowed aloud|principal principle|which witch|been bean|ten tin".split('|')
E={}
for g in ES:
    g=g.split()
    for a in g: E.setdefault(a.lower(),set()).update(g)
del E['ten'],E['been']
def yaz(w):
    k=w.lower(); S={w.upper()}|{x.upper() for x in E.get(k,())}
    for a in list(S):
        if 'TH' in a:
            S|={a.replace('TH','T'),a.replace('TH','D' if a.startswith('TH') and k in('the','this','that','these','those','they','them','then','there','their','than') else 'S')}
        if a.startswith('W') and len(a)>2 and not a.startswith('WR'): S.add('V'+a[1:].lstrip('H'))
    return sorted(S)
