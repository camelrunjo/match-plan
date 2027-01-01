# Exact positions for the Arab squads from Reep (CC0), matched by name, line and nationality.
import json,re,collections,glob,csv
src=open('pack.py').read();src=src[:src.index('mn=lambda')].replace("    P[r['reep_id']]=(q,r['date_of_birth'],r['name'])","    P[r['reep_id']]=(q,r['date_of_birth'],r['name']);NAT[r['reep_id']]=r['nationality']")
NAT={};exec(src)
def h(s):
    n=2166136261
    for c in s.encode():n=((n^c)*16777619)&0xffffffff
    r=''
    while n:n,x=divmod(n,36);r='0123456789abcdefghijklmnopqrstuvwxyz'[x]+r
    return 'w'+r
H=collections.defaultdict(set)
for i,(q,d,n) in P.items():H[h(n)].add(i)
LAND={'ksa':'Saudi Arabia','jor':'Jordan','egy':'Egypt','uae':'United Arab Emirates','qat':'Qatar','kuw':'Kuwait','bhr':'Bahrain','omn':'Oman','irq':'Iraq','mar':'Morocco','alg':'Algeria','tun':'Tunisia'}
OK={'GK':['GK'],'DF':['CB','LB','RB','DM'],'MF':['DM','CM','AM','LW','RW'],'FW':['LW','RW','ST','AM']}
def look(k,en,line,land):
    def pick(c,need):
        c=[i for i in c if P[i][0] in OK[line]]
        if land and len({P[i][0] for i in c})>1:
            z=[i for i in c if land in NAT[i]];c=z or c
        s={P[i][0] for i in c};return s.pop() if len(s)==1 else None
    for c in(H.get(k,()),idx.get(key(en),())):
        r=pick(c,1)
        if r:return r
    T=[t for t in norm(en).split() if len(t)>2 and t not in('bin','ben','abu','abdul')]
    if len(T)>=2:
        cnt=collections.Counter(i for t in T for i in tok.get(t,()));c=[i for i,n in cnt.items() if n>=len(T) and (not land or land in NAT[i])]
        return pick(c,1)
def snd(t):
    for a,b in(('ph','f'),('kh','k'),('gh','g'),('dh','d'),('th','t'),('sh','s'),('ch','s'),('q','k'),('c','k'),('z','s'),('ou','u'),('j','g')):t=t.replace(a,b)
    t=re.sub(r'(.)\1+',r'\1',t);return t[:1].translate(str.maketrans('eiouy','aaaaa'))+re.sub('[aeiouyhw]','',t[1:])
def sk(n):return frozenset(snd(t) for t in norm(n.replace('-',' ')).split() if t not in('al','el','bin','ben','abu','abou','de','da'))
SND=collections.defaultdict(set)
for i,(q,d,n) in P.items():
    if len(sk(n))>1 and (not d[:4] or int(d[:4])>=1986):SND[sk(n)].add(i)
for r in csv.DictReader(open(D+'names.csv')):
    if r['reep_id'] in P and len(sk(r['alias']))>1:SND[sk(r['alias'])].add(r['reep_id'])
def sound(en,line,land):
    # same name by sound, same country, and every such player has the same position
    c=[i for i in SND.get(sk(en),()) if land in NAT[i] and (line is None or P[i][0] in OK[line])];s={P[i][0] for i in c};return s.pop() if len(s)==1 else None
if __name__=='__main__':
    out={};st={}
    for f in sorted(glob.glob('saudi-n/fanpulse/public/squads/*.json')):
        lg=f[-8:-5]
        if lg not in LAND and lg!='nat':continue
        a=b=0
        for t,v in json.load(open(f))['t'].items():
            for q in v['p']:
                b+=1;r='GK' if q[2]=='GK' else look(q[0],q[4] or '',q[2],LAND.get(lg))
                if r:a+=1;out[q[0]]=r
        st[lg]=(a,b,round(a/b*100))
    print(st);json.dump(out,open('data/lsa/reep.json','w'))
    print(list(NAT.values())[:5],collections.Counter(out.values()))
