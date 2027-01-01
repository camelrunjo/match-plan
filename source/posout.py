import json,glob
from posit import exact,guest,LAND
SURE={'W':['RW','LW'],'FB':['RB','LB']}
def all_():
    R=json.load(open('data/lsa/raw.json'));O={};S={}
    for f in sorted(glob.glob('saudi-n/fanpulse/public/squads/*.json')):
        lg=f[-8:-5]
        if len(lg)!=3 or lg=='pos':continue
        for t,v in json.load(open(f))['t'].items():
            for q in v['p']:
                p,a,s=exact(q[0],q[4] or '',q[2],LAND.get(lg))
                if not s or s<=S.get(q[0],0):continue
                S[q[0]]=s;l=SURE.get(p,[p])+[x for x in a if x not in SURE.get(p,[p])];l=[y for x in l for y in SURE.get(x,[x])];O[q[0]]=list(dict.fromkeys(l))[:4]
    for lg,F in R['form'].items():
        if lg=='meta':continue
        for k,v in F['n'].items():
            g=guest(v[0],LAND[lg])
            if g:O[k]=[g[0]]
    return O
if __name__=='__main__':
    O=all_();json.dump({k:','.join(v) for k,v in O.items()},open('saudi-n/fanpulse/public/squads/pos.json','w'),separators=(',',':'));json.dump(O,open('data/lsa/pos.json','w'));print(len(O))
