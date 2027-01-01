# The Gulf leagues: app/packs/{ua,qa,kw}.json, from public Wikipedia pages only (CC BY-SA 4.0). Same method as arab.py, with two differences:
# the days of the matches are not known (the tables were filled in weeks later), so they are kept in order of appearance and the app shows the season only ("q" in the id);
# and a club is offered as "my team" only if its squad is really this season's: most of its players with a page must be at the club now.
import json,re,datetime,collections
from wiki import *
from pack import norm
A=json.load(open('data/gulf/raw.json'));XP=json.load(open('data/lsa/pos.json'));FIX=json.load(open('data/lsa/fp.json'));TZ=datetime.timezone(datetime.timedelta(hours=3));TODAY='2027-01-01'
day=lambda t:datetime.datetime.fromtimestamp(t/1000,TZ).strftime('%Y-%m-%d')
N=lambda s:[x.split('|') for x in s.strip().split('\n')]   # key|arabic|english|codes
L={'ua':('uae','UAE Pro League',26,'2026-08-14',N('''ain|العين|Al Ain|AIN
wasl|الوصل|Al Wasl|WAS
shabab|شباب الأهلي|Shabab Al Ahli|SAD
sharjah|الشارقة|Sharjah|SHR
wahda|الوحدة|Al Wahda|WAH
jazira|الجزيرة|Al Jazira|JAZ
nasr|النصر|Al Nasr|NAS
baniyas|بني ياس|Baniyas|YAS
ajman|عجمان|Ajman|AJM
khorfakkan|خورفكان|Khor Fakkan|KHF
kalba|كلباء|Kalba|KAL
dhafra|الظفرة|Al Dhafra|DHF
hatta|حتا|Hatta|HAT
dubaiutd|يونايتد|United|UFC'''),{'BTH':('Al Bataeh','البطائح'),'DAF':('Dibba','دبا')}),
 'qa':('qat','Qatar Stars League',22,'2026-08-14',N('''sadd|السد|Al Sadd|SAD
duhail|الدحيل|Al Duhail|DUH
rayyan|الريان|Al-Rayyan|RAY
gharafa|الغرافة|Al-Gharafa|GHA
arabi|العربي|Al-Arabi|ARA
wakrah|الوكرة|Al-Wakrah|WAK
ahli|الأهلي|Al Ahli|AHL
qatar|قطر|Qatar SC|QAT
shamal|الشمال|Al-Shamal|SHA
sailiya|السيلية|Al-Sailiya|SAI
shahaniya|الشحانية|Al Shahaniya|SHH
lusail|لوسيل|Lusail|LUS'''),{'UMM':('Umm Salal','أم صلال')}),
 'kw':('kuw','Kuwaiti Premier League',22,'2026-08-25',N('''kuwait|الكويت|Kuwait SC|KUW
qadsia|القادسية|Qadsia|QAD
arabi|العربي|Al-Arabi|ARA
kazma|كاظمة|Kazma|KAZ
salmiya|السالمية|Al-Salmiya|SAL
nasr|النصر|Al-Nasr|NAS
fahaheel|الفحيحيل|Fahaheel|FAH
shabab|الشباب|Al-Shabab|SHA
tadamon|التضامن|Al-Tadamon|TAD
jahra|الجهراء|Al-Jahra|JAH
sahel|الساحل|Al-Sahel|SAH
sulaibikhat|الصليبيخات|Sulaibikhat|SUL'''),{}),
 'bh':('bhr','Bahraini Premier League',22,'2026-08-20',N('''muharraq|المحرق|Al-Muharraq|MUH
khaldiya|الخالدية|Al-Khaldiya|KHA
riffa|الرفاع|Al-Riffa|RIF
ahli|الأهلي|Al-Ahli|AHL
ali|عالي|A'Ali|ALI AAL
hidd|الحد|Al-Hidd|HID
ittifaq|الاتفاق|Al-Ittifaq|ITT
najma|النجمة|Al-Najma|NAJ
eastriffa|الرفاع الشرقي|East Riffa|ERI
malkiya|المالكية|Malkiya|MAL
manama|المنامة|Manama|MAN
sitra|سترة|Sitra|SIT'''),{'SHB':('Al-Shabab','الشباب'),'SHA':('Al-Shabab','الشباب'),'BHR':('Bahrain SC','البحرين'),'BAH':('Bahrain SC','البحرين'),'BUD':('Budaiya','البديع'),'ITH':('Al-Ittihad','الاتحاد')}),
 'om':('omn','',22,'2026-08-20',N('''seeb|السيب|Al-Seeb|
dhofar|ظفار|Dhofar|
nahda|النهضة|Al-Nahda|
oman|عُمان|Oman Club|
shabab|الشباب|Al-Shabab|
nasr|النصر|Al-Nasr|
sohar|صحار|Sohar|
saham|صحم|Saham|
sur|صور|Sur|
bahla|بهلا|Bahla|
fanja|فنجاء|Fanja|
musannah|المصنعة|Al-Musannah|'''),{})}
def table(x):return [(a,b,[int(h),int(g)]) for a,b,h,g in re.findall(r'\|\s*match\d*_(\w+?)_(\w+?)\s*=\s*(?:\[\S+\s+)?(\d+)\s*[–−-]\s*(\d+)',x)]
idx={}
# Checked by hand, 1 January 2027. NOW: squads that are this season's though few players' pages say so. WAS: squads last updated before the summer, or that nothing confirms.
NOW={'qat.lusail','kuw.kuwait','kuw.qadsia','kuw.arabi'};WAS={'uae.dhafra','kuw.kazma','kuw.fahaheel','kuw.shabab','kuw.tadamon','kuw.jahra','kuw.sahel','kuw.sulaibikhat'}
# Bahrain and Oman are left out: no squad there could be confirmed (most are from 2019 to 2024), and Oman has no results table.
del L['bh'],L['om']
for pid,(lg,en,G,first,cl,DN) in L.items():
    SQ=json.load(open(f'../../saudi-n/fanpulse/public/squads/{lg}.json'))['t'];ID={c[0]:i+1 for i,c in enumerate(cl)};C={z:c[0] for c in cl for z in c[3].split()}
    dn={};down={}
    for k,v in DN.items():down[k]=dn.setdefault(v,900+len(dn))
    num_=lambda c:ID[C[c]] if c in C else down[c]
    ms=[];P26=set()
    for yr,lo,hi in(('2025–26','2025-08-15','2026-05-31'),('2026–27',first,'2026-12-31')) if en else ():
        H={tuple(re.sub(r'^match\d*_|#.*$','',k).split('_')):t[:10] for k,(t,v) in sorted(A['hist'][f'en:{yr} {en}'].items(),reverse=True)};seen=collections.Counter()
        for a,b,s in table(A['season'][f'{yr} {en}']['x']):
            d=max(lo,min(hi,H.get((a,b),hi)))
            if lg=='bhr' and yr=='2025–26':a,b=['ITH' if z=='ITT' else z for z in(a,b)]
            h,w=num_(a),num_(b);seen[h,w]+=1;ms.append(dict(d=d,h=h,a=w,s=s))
            if yr=='2026–27':P26.add((h,w))
        print(pid,yr,len(ms),'results so far; pairs twice',sum(v>1 for v in seen.values()))
    ms.sort(key=lambda m:m['d']);[m.update(i=f'{pid}q{i}') for i,m in enumerate(ms)]
    K=lambda c:c.split('.')[1];nx=[dict(i=f'{pid}{i}',d=day(f['t']),h=ID[K(f['h'])],a=ID[K(f['a'])]) for i,f in enumerate(FIX['F']) if f['lg']==lg and day(f['t'])>=TODAY]
    ms+=sorted([m for m in nx if (m['h'],m['a']) not in P26],key=lambda m:m['d'])
    gd=collections.Counter();n=collections.Counter()
    for m in ms:
        if 's' in m and m['d']>=first:n.update([m['h'],m['a']]);x=m['s'][0]-m['s'][1];gd[m['h']]+=x;gd[m['a']]-=x
    # league rounds by a given day: spread evenly from the start to the last table
    R=max(n.values()) if n else 12;R=11 if lg=='kuw' else R;t0=datetime.date.fromisoformat(first);played=lambda u:max(0,min(R,round(R*(u-t0).days/(datetime.date(2026,12,27)-t0).days)))
    GO={};g=0;x=A['season'].get(f'2026–27 {en}',{}).get('x','');i=re.search(r'===?\s*Top (?:goal)?\s?scorers',x)
    if i:
        x=x[i.end():];x=x[:x.index('\n==')]
        for r in re.split(r'\n\|-',x):
            w=re.search(r'\{\{[^}]*(?:flagicon|flag\|icon|fbicon)[^}]*\}\}\s*([^\n]+)',r);q=re.findall(r'^\s*\|[^\n]*?(\d+)\s*$',r[w.end():] if w else '',re.M)
            if w:g=int(q[-1]) if q else g;GO[norm(re.sub(r'\s*\(.*?\)','',plain(w[1])))]=g
    PX={}
    for k,v in A['players'].items():PX[norm(re.sub(r'\s*\(.*?\)','',k))]=v['x']
    for c in A['clubs'].values():
        for m in re.finditer(r'\[\[([^\]|]+)\|([^\]]+)\]\]',c['x']):
            if m[1].strip() in A['players']:PX.setdefault(norm(m[2]),A['players'][m[1].strip()]['x'])
    print('  played',dict(collections.Counter(n.values())),'scorers',GO);teams=[];tot=collections.Counter();hit=set()
    for c in cl:
        S=SQ.get(f'{lg}.{c[0]}',{'p':[],'s':'','d':''});me={x for x in norm(re.sub(r'\(.*?\)','',S['s'][3:])).split() if x not in('al','sc','fc','f','c','club','scsc')};P=[];left=[];moved=[];pg=here_=0
        mine=lambda z:not RES.search(z.strip()) and bool(me) and me<=set(norm(z).split())
        for q in S['p']:
            if not re.fullmatch(r'[\w-]+',q[0]):continue
            b=next(tpl(PX.get(norm(q[4] or ''),''),r'infobox football biography[^|\n}]*'),None);I=fields(b) if b else {};r,g,cp,here,gone=level(I,mine,played,G,t0) if I else (None,0,0,True,False)
            if I:
                pg+=1;here_+=here;up=''
                try:up=date(I.get('club_update') or I.get('club-update') or '')
                except ValueError:pass
                cur=plain(I.get('currentclub') or I.get('current_club') or I.get('current club') or '')
                if gone:left.append(q[3]);continue
                if not here and up>='2026-07-15' and cur and not mine(re.sub(r'\(.*','',cur)):moved.append(q[3]+' → '+cur[:25]);continue
            s=GO.get(norm(q[4] or ''))
            if s:hit.add(norm(q[4]));r=max(r or 0,.8);g=max(g,s/max(1,n[ID[c[0]]] if lg!='kuw' else 3))
            z=XP.get(q[0]);tot['n']+=1;tot['level']+=r is not None;tot['exact']+=bool(z)
            P.append([q[0],q[3],q[1] or '',(z or [LN.get(q[2],'CM')])[0],worth(r,g,q[2],cp,gd[ID[c[0]]]/max(1,n[ID[c[0]]])),0,q[4] or q[3],(z or [0])[1:],int(not z)])
        w=f'{lg}.{c[0]}';old=w not in NOW and (w in WAS or pg>=6 and here_<pg*.5 or '2000'<S['d']<'2026-01');few=len(P)<14 or not any(p[3]=='GK' for p in P)
        print('  ',c[2],len(P),'dated',S['d'],f'at the club {here_}/{pg}','OLD' if old else '','FEW' if few else '','| left',left,'| moved',moved,'|',[(p[4],p[1]) for p in sorted(P,key=lambda p:-p[4])[:3]])
        teams.append(dict(id=ID[c[0]],en=c[2],ar=c[1],p=[] if old else P,**({'y':1} if old or few else {})))
    for v,i in dn.items():teams.append(dict(id=i,en=v[0],ar=v[1],p=[],x=1))
    print('  ',dict(tot),'scorers not found',set(GO)-hit);json.dump(dict(teams=teams,m=ms,squads=TODAY),open(f'app/packs/{pid}.json','w'),ensure_ascii=False,separators=(',',':'))
    print(pid,len(cl),'clubs, to pick',sum(not t.get('y') and not t.get('x') for t in teams),sum(len(t['p']) for t in teams),'players',sum('s' in m for m in ms),'results',sum('s' not in m for m in ms),'to come')
