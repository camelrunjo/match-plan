# One exact position (and others he plays) per player: Wikipedia infobox, its first lines, then Reep.
import json,re,glob,collections
from posreep import look,LAND,sound,key,idx,P,NAT
W=json.load(open('data/lsa/wp.json'))
R=[('GK',r'goal ?keeper|حارس'),('LB',r'left[- ]?(?:wing[- ]?|full[- ]?)?backs?\b|ظهير (?:ال)?[أا]يسر|الظهير الأيسر|مدافع أيسر'),('RB',r'right[- ]?(?:wing[- ]?|full[- ]?)?backs?\b|ظهير (?:ال)?[أا]يمن|الظهير الأيمن|مدافع أيمن'),('FB',r'(?<!left )(?<!right )(?:full|wing)[- ]?backs?\b|^ظهير$'),
('CB',r'cent(?:re|er|ral)[- ]?(?:half|back|defender)s?\b|sweeper|قلب (?:ال)?دفاع|مدافع وسط|متوسط دفاع'),('DM',r'(?:defensive|holding)[- ]mid\w*|وسط (?:ال)?(?:مدافع|دفاعي|محور)|الوسط المدافع|الوسط المحور|محور|ارتكاز'),('AM',r'attacking[- ]mid\w*|playmaker|number 10|وسط (?:ال)?(?:مهاجم|هجومي)|الوسط المهاجم|صانع (?:ال)?[أا]لعاب'),('CM',r'(?:central|centre|center|box[- ]to[- ]box)[- ]mid\w*|وسط مركزي|وسط الميدان'),
('LW',r'left[- ]?(?:winger|wing|midfielder|forward)\b(?!-?[- ]?back)|جناح (?:ال)?[أا]يسر|الجناح الأيسر'),('RW',r'right[- ]?(?:winger|wing|midfielder|forward)\b(?!-?[- ]?back)|جناح (?:ال)?[أا]يمن|الجناح الأيمن'),('W',r'(?<!left )(?<!left-)(?<!right )(?<!right-)\bwingers?\b|^(?:لاعب )?(?:ال)?جناح$|wide midfielder'),('ST',r'striker|cent(?:re|er)[- ]?forward|رأس حربة|قلب هجوم|مهاجم صريح')]
LINE={'GK':{'GK'},'DF':{'CB','LB','RB','FB','DM'},'MF':{'DM','CM','AM','LW','RW','W','RB','LB','FB'},'FW':{'LW','RW','W','ST','AM'}}
def read(t,line):
    f=[]
    for c,r in R:
        for m in re.finditer(r,t or '',re.I):f.append((m.start(),c))
    o=[]
    for _,c in sorted(f):
        if c not in o and c in LINE[line]:o.append(c)
    return o
def exact(k,en,line,land):
    """position, others, sure: 2 exact, 1 side unknown (winger or full-back), 0 only the line is known"""
    if line=='GK':return'GK',[],2
    w=W.get(k,['','','']);a=read(w[0],line);b=read(w[2],line);r=look(k,en,line,land) or (land and sound(en,line,land));o=a+[x for x in b if x not in a]
    if r and not o:o=[r]
    for two,(l,x) in(('W',('LW','RW')),('FB',('LB','RB'))):
        if two in o:
            s=[z for z in(l,x) if z in o] or ([r] if r in(l,x) else []);i=o.index(two);o=[z for z in o if z!=two]
            if s:o=[z for z in o if z not in s] if i==0 else o;o=o[:i]+[z for z in s if z not in o]+o[i:]
            else:
                o=[z for z in o if z not in(l,x)]
                if i==0:return two,o[:3],1
                o=o[:i]+[l,x]+o[i:]
    if r and r not in o and o:o.append(r)
    # "Forward" on his page, and nothing else: a striker unless the register says a wing
    if not o and line=='FW' and re.search(r'\bforward|مهاجم|هجوم',(w[0]+' '+w[2]),re.I):return'ST',[],2 if w[1]=='l' else 1
    return(o[0],o[1:4],2) if o else({'DF':'CB','MF':'CM','FW':'ST'}[line],[],0)
def guest(name,land):
    # a player only the results service names: no line is known, so the register must be unanimous
    c=list(idx.get(key(name),()));s={P[i][0] for i in c}
    if len(s)>1:s={P[i][0] for i in c if land in NAT[i]}
    r=s.pop() if len(s)==1 else sound(name,None,land);return(r,[],2) if r else None
if __name__=='__main__':
    U=[]
    for f in sorted(glob.glob('saudi-n/fanpulse/public/squads/*.json')):
        lg=f[-8:-5]
        if lg not in LAND and lg!='nat':continue
        c=collections.Counter();P=collections.Counter()
        for t,v in json.load(open(f))['t'].items():
            for q in v['p']:
                x=exact(q[0],q[4] or '',q[2],LAND.get(lg));c[x[2]]+=1;P[x[0]]+=x[2]>0
                if t in('ksa.hilal','ksa.nassr'):print(t[4:],q[4],q[2],x,end=' ; ')
        print('\n',lg,dict(c),round(100*(c[2]+c[1])/sum(c.values())),'%',dict(P))
