# The Jordanian and Saudi leagues: app/packs/{jo,sa}.json, from public Wikipedia pages only (CC BY-SA 4.0).
# Squads: public/squads/{jor,ksa}.json, exact places: pos.json (Wikipedia and Reep). Results: the league pages' results tables, this season and last.
# Dates: the clubs' own season pages where there is one; for the rest, the day the result first appeared in the page's history (raw: data/ar/hist.json), so a day or a few late.
# Levels: a first estimate from the players' infoboxes and the league's top scorers. No line-ups.
import json,re,sys,datetime,collections
from wiki import *
from pack import norm
D=json.load(open('../../data/ar/raw.json'));H=json.load(open('../../data/ar/hist.json'));XP=json.load(open('../../data/lsa/pos.json'));FIX=json.load(open('../../data/lsa/fp.json'));TZ=datetime.timezone(datetime.timedelta(hours=3))
day=lambda t:datetime.datetime.fromtimestamp(t/1000,TZ).strftime('%Y-%m-%d');TODAY='2027-01-01'
L={'jo':('jor','Jordanian Pro League',18,'2026-09-03',dict(ARA='arabi',BAQ='baqaa',BQA='baqaa',ALF='faisaly',ALH='hussein',ALJ='jazeera',ALR='ramtha',ASA='salt',ALW='wehdat',DOQ='dougra',SHA='shabab'),{'ALA':('Al-Ahli (Amman)','الأهلي (عمّان)'),'SRH':('Al-Sarhan','السرحان')}),
   'sa':('ksa','Saudi Pro League',34,'2026-08-13',dict(ABH='abha',AHL='ahli',ETT='ettifaq',FAI='faisaly',FSY='faisaly',FAT='fateh',FAY='fayha',HAZ='hazem',HIL='hilal',ITT='ittihad',KHJ='khaleej',KHO='kholood',NSR='nassr',QAD='qadsiah',RIY='riyadh',SHB='shabab',TWN='taawoun',DIR='diriyah',NEO='neom'),{'NAJ':('Al-Najma','النجمة'),'OKH':('Al-Okhdood','الأخدود'),'DAM':('Damac','ضمك')})}
EN={'al-ahli':'ahli','al-hilal':'hilal','al hilal':'hilal','al-ittihad':'ittihad','al-nassr':'nassr','al-qadsiah':'qadsiah','al qadsiah':'qadsiah','al-diriyah':'diriyah','diriyah':'diriyah','abha':'abha','al-kholood':'kholood','al-riyadh':'riyadh','al-hazem':'hazem','al-fateh':'fateh','al-fayha':'fayha','al-khaleej':'khaleej','al-shabab':'shabab','al taawoun':'taawoun','al-taawoun':'taawoun','al-faisaly':'faisaly','al faisaly':'faisaly','al-ettifaq':'ettifaq','neom':'neom',
    'al-wehdat':'wehdat','dougra':'dougra',"al-baqa'a":'baqaa','al-salt':'salt','al-ramtha':'ramtha','al-jazeera':'jazeera','al-hussein':'hussein','shabab al-ordon':'shabab','al-arabi':'arabi'}
def table(x):
    o={};n=collections.Counter()
    for a,b,h,g in re.findall(r'\|\s*match\d*_(\w+?)_(\w+?)\s*=\s*(?:\[\S+\s+)?(\d+)\s*[–−-]\s*(\d+)',x):n[a,b]+=1;o[a,b,n[a,b]]=[int(h),int(g)]
    return o
def seen(h):
    o={}
    for k,(t,v) in h.items():
        m=re.match(r'match\d*_(\w+?)_(\w+?)(?:#(\d))?$',k);o[m[1],m[2],int(m[3] or 1)]=t[:10]
    return o
for pid,(lg,en,G,first,C,DN) in L.items():
    SQ=json.load(open(f'../../saudi-n/fanpulse/public/squads/{lg}.json'))['t'];cl=next(l for l in FIX['L'] if l['id']==lg)['clubs'];ID={c['id'].split('.')[1]:i+1 for i,c in enumerate(cl)};down={k:900+i for i,k in enumerate(DN)}
    num_=lambda c:ID[C[c]] if c in C else down[c]
    box={}
    for k,v in D['season'].items():
        if not re.search(r'season$',k) or '2026–27' not in k or (k.find('Faisaly SC')>0)!=(lg=='jor') or 'Arabi' in k:continue
        for b in tpl(v['x'],'football ?box(?: collapsible)?'):
            f=fields(b);r=(f.get('round') or '').strip();a,z=[EN.get(re.sub(r'\{\{.*?\}\}','',plain(f.get(q))).strip().lower()) for q in('team1','team2')];d=date(f.get('date'))
            if r.isdigit() and a and z and d>=first and 'fbaicon' not in f.get('team1','')+f.get('team2',''):
                s=re.search(r'(\d+)\s*[–−-]\s*(\d+)',plain(f.get('score')));box[ID[a],ID[z]]=(d,[int(s[1]),int(s[2])] if s else None)
    ms=[];P26={}
    for yr in('2025–26','2026–27'):
        T=table(D['season'][f'{yr} {en}']['x']);S=seen(H[f'en:{yr} {en}']);A={}
        if lg=='ksa' and yr=='2026–27':A={(num_(a),num_(b)):d for (a,b,n),d in seen(H['ar:الدوري السعودي للمحترفين 2026–27']).items()}
        if yr=='2026–27' and lg=='ksa':
            for (a,b,n),s in table(D['arseason']['الدوري السعودي للمحترفين 2026–27']['x']).items():
                a,b=[next(c for c in C if C[c]==C[q] and c!='FSY') for q in(a,b)]
                if (a,b,1) not in T:print('  only in the Arabic table',a,b,s);T[a,b,1]=s
                elif T[a,b,1]!=s:print('  tables differ',a,b,T[a,b,1],s)
        late=0
        for (a,b,n),s in T.items():
            h,w=num_(a),num_(b);d=S.get((a,b,n));e=A.get((h,w));d=min(x for x in(d,e) if x) if d or e else None;x=box.get((h,w)) if yr=='2026–27' else None
            if x and x[1]:
                if x[1]!=s:print('  club page differs',a,b,s,x)
                late=max(late,(datetime.date.fromisoformat(d)-datetime.date.fromisoformat(x[0])).days) if d else late;d=x[0]
            if not d:print('  no date',yr,a,b,s);continue
            ms.append(dict(d=d,h=h,a=w,s=s))
            if yr=='2026–27':P26[h,w]=1
        print(pid,yr,'results',len(T),'| latest entry after a known date, days:',late)
    K=lambda c:c.split('.')[1]
    nx={(ID[K(f['h'])],ID[K(f['a'])]):day(f['t']) for f in FIX['F'] if f['lg']==lg}
    for k,(d,s) in box.items():
        if not s and d>=TODAY:
            if k in nx and nx[k]!=d:print('  next differs',k,nx[k],d)
            nx[k]=d
    ms+=[dict(d=d,h=h,a=a) for (h,a),d in nx.items() if d>=TODAY and (h,a) not in P26];ms.sort(key=lambda m:m['d']);[m.update(i=f'{pid}{i}') for i,m in enumerate(ms)]
    gd=collections.Counter();n=collections.Counter()
    for m in ms:
        if 's' in m and m['d']>=first:n.update([m['h'],m['a']]);x=m['s'][0]-m['s'][1];gd[m['h']]+=x;gd[m['a']]-=x
    print('  played each',dict(collections.Counter(n.values())))
    ds=sorted(m['d'] for m in ms if 's' in m and m['d']>=first);played=lambda u:min(G,sum(d<=str(u) for d in ds)*2//len(ID));start=datetime.date.fromisoformat(first)
    # top scorers of this season
    x=D['season'][f'2026–27 {en}']['x'];i=re.search(r'===?\s*Top (?:goal)?scorers',x);x=x[i.end():];x=x[:x.index('\n==')];GO={};g=0
    for r in x.split('\n|-'):
        w=re.search(r'(?:flagicon|flag\|icon|fbicon)[^}]*\}\}\s*([^\n]+)',r);q=re.findall(r'(?:center\||\|)\s*\'*(\d+)\'*\s*(?:\}\}|$|\n)',r+'\n')
        if w and q:g=int(q[-1]) if len(q)>1 or 'rowspan' in r.split('flag')[-1] or not re.match(r'\s*\n?\|\s*\{\{flag',r) or len(q)==1 and g==0 else g;GO[norm(plain(w[1]))]=g
    print('  scorers',GO);hit=set();teams=[];PX={};tot=collections.Counter()
    for k,v in D['players'].items():PX[norm(re.sub(r'\s*\(.*?\)','',k))]=v['x']
    for c in D['clubs'].values():
        for m in re.finditer(r'\[\[([^\]|]+)\|([^\]]+)\]\]',c['x']):
            if m[1].strip() in D['players']:PX.setdefault(norm(m[2]),D['players'][m[1].strip()]['x'])
    for c in cl:
        k=c['id'].split('.')[1];S=SQ[c['id']];me={x for x in norm(S['s'][3:]).split() if x not in('al','sc','fc','club','sfc','saudi','irbid','amman','jeddah')};P=[];left=[]
        mine=lambda z:not RES.search(z.strip()) and me<=set(norm(z).replace('dougra','doqara').split())|{'x'}
        for q in S['p']:
            if not re.fullmatch(r'[\w-]+',q[0]):continue
            b=next(tpl(PX.get(norm(q[4] or ''),''),r'infobox football biography[^|\n}]*'),None);I=fields(b) if b else {};r,g,cp,here,gone=level(I,mine,played,G,start) if I else (None,0,0,True,False)
            if gone:left.append(q[3]);continue
            s=GO.get(norm(q[4] or ''))
            if s:hit.add(norm(q[4]));r=max(r or 0,.8);g=max(g,s/max(1,n[ID[k]]))
            z=XP.get(q[0]);tot['n']+=1;tot['page']+=bool(I);tot['level']+=r is not None;tot['exact']+=bool(z)
            P.append([q[0],q[3],q[1] or '',(z or [LN.get(q[2],'CM')])[0],worth(r,g,q[2],cp,gd[ID[k]]/max(1,n[ID[k]])),0,q[4] or q[3],(z or [0])[1:],int(not z)])
        print('  ',c['en'],len(P),'squad dated',S['d'],'| left',left,'| best',[(p[4],p[1],p[3]) for p in sorted(P,key=lambda p:-p[4])[:5]]);teams.append(dict(id=ID[k],en=c['en'],ar=c['ar'],p=P,**({'y':1} if len(P)<14 or not any(p[3]=='GK' for p in P) else {})))
    print('  ',dict(tot),'scorers not found',set(GO)-hit)
    for k,i in down.items():teams.append(dict(id=i,en=DN[k][0],ar=DN[k][1],p=[],x=1))
    json.dump(dict(teams=teams,m=ms,squads=TODAY),open(f'app/packs/{pid}.json','w'),ensure_ascii=False,separators=(',',':'));print(pid,len(ID),'clubs',sum(len(t['p']) for t in teams),'players',sum('s' in m for m in ms),'results',sum('s' not in m for m in ms),'to come')
