# Arab leagues for the match plan: season results and line-ups (Live-Score-API, via FanPulse365), squads (Wikipedia) and fixtures.
import json,datetime as dt,re
R=json.load(open('data/lsa/raw.json'));FP=json.load(open('data/lsa/fp.json'));TZ=dt.timezone(dt.timedelta(hours=3))
now=dt.datetime.now(TZ);day=lambda t:dt.datetime.fromtimestamp(t/1000,TZ).strftime('%Y-%m-%d');POS={'GK':'GK','DF':'CB','MF':'CM','FW':'ST'}
XP=json.load(open('data/lsa/pos.json'));WANT=['ksa','jor','uae','qat','kuw','bhr','omn','irq','egy','mar','alg','tun','nat'];LG={l['id']:(i,l) for i,l in enumerate(FP['L'])};idx=[]
def mins(M,c):
    ms=[(m,m['L'][0 if m['h']==c else 1]) for m in M if 'L' in m and c in(m['h'],m['a'])];ms=[l for m,l in ms if len(l['s'])>6][-10:]
    if len(ms)<3:return None
    o={}
    for l in ms:
        on={k:0 for k in l['s']}
        for a,b,t in sorted(l['u'],key=lambda u:u[2]):
            t=min(90,t)
            if b in on:o[b]=o.get(b,0)+t-on.pop(b)
            on[a]=t
        for k,s in on.items():o[k]=o.get(k,0)+90-s
    return {k:v/90/len(ms) for k,v in o.items()}
for lg in WANT:
    i,l=LG[lg];F=R['form'].get(lg,{'m':[],'n':{}});ID={c['id']:10000+i*100+j for j,c in enumerate(l['clubs'])}
    try:SQ=json.load(open(f'saudi-n/fanpulse/public/squads/{lg}.json'))['t']
    except FileNotFoundError:SQ={}
    T=[];has={}
    for c in l['clubs']:
        M=mins(F['m'],c['id']);p=[[q[0],q[3],q[1] or '',XP.get(q[0],[POS.get(q[2],'CM')])[0],round(5.8+1.4*M.get(q[0],0),1) if M else 6,0,q[4] or q[3],XP.get(q[0],[0])[1:],int(q[0] not in XP)] for q in SQ.get(c['id'],{}).get('p',[]) if re.fullmatch(r'[\w-]+',q[0])]
        for k,s in (M or {}).items():
            if re.fullmatch(r'z\d+',k) and k in F['n'] and s>=.2:n=F['n'][k];p.append([k,n[0],n[1] or '',XP.get(k,['GK' if n[1]==1 else 'CM'])[0],6,0,n[0],XP.get(k,[0])[1:],int(k not in XP and n[1]!=1)])
        has[c['id']]={x[0] for x in p};t=dict(id=ID[c['id']],en=c['en'],ar=c['ar'],p=p,tm=1 if M else 0)
        if len(p)<14 or not any(x[3]=='GK' for x in p):t['y']=1
        T.append(t)
    ms=[];seen=set()
    for m in F['m']:
        if m['h'] not in ID or m['a'] not in ID:continue
        seen.add((m['h'],m['a']));o=dict(i='L%d'%m['i'],d=m['d'],h=ID[m['h']],a=ID[m['a']],s=m['s'])
        if 'L' in m:
            S=[has[m['h']],has[m['a']]];o['L']=[dict(f='',s=[k for k in x['s'] if k in S[j]],u=[u for u in x['u'] if u[0] in S[j] and u[1] in S[j]],b=[b for b in x['b'] if b[0] in S[j]]) for j,x in enumerate(m['L'])]
            o['g']=[[g[0],g[1],g[2],g[3],g[4] if g[4] in S[g[0]] else None] for g in m['g'] if g[1] in S[g[0]]]
        ms.append(o)
    fx={f['id']:f for f in FP['F'] if f['lg']==lg}
    for k,m in R['fix'].get(lg,{}).items():fx[k]={**fx.get(k,{}),**m}
    for k,m in fx.items():
        if m['h'] not in ID or m['a'] not in ID or m.get('x') or m.get('st')=='pp':continue
        o=dict(i='F'+k.replace('.','_'),d=day(m['t']),h=ID[m['h']],a=ID[m['a']])
        if m.get('st')=='ft':
            if (m['h'],m['a']) in seen:continue
            ms.append({**o,'s':[m['hs'],m['as']]})
        elif m['t']/1000>now.timestamp():ms.append(o)
    ms.sort(key=lambda m:m['d']);json.dump(dict(teams=T,m=ms,up=F.get('up')),open(f'app/packs/f{lg}.json','w'),ensure_ascii=False,separators=(',',':'))
    r=sum('s' in m for m in ms);n=sum('L' in m for m in ms);own=sum('y' not in t for t in T)
    idx.append([lg,l['ar'],l['en'],len(T),r,n]);print(lg,'teams',len(T),'usable',own,'results',r,'line-ups',n,'coming',len(ms)-r,'timed',sum(t['tm'] for t in T))
s=open('app/jordan.js').read()
L='const FDAT='+json.dumps(now.strftime('%Y-%m-%d'))+',FDL='+json.dumps(idx,ensure_ascii=True,separators=(',',':'))+';'
s=re.sub(r'const FDAT=.*;\n',lambda _:L+'\n',s) if 'const FDAT=' in s else s.replace('function makeOpen(){',L+'\nfunction makeOpen(){',1)
open('app/jordan.js','w').write(s)
