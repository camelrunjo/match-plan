import json,csv,re,unicodedata,collections,os
D='data/';FB=D+'football.json/';WC=D+'worldcup.json/2026/'
def norm(s):
    s=s.replace('ø','o').replace('Ø','o').replace('ł','l').replace('Ł','l').replace('ß','ss').replace('đ','d').replace('Đ','d').replace('ı','i').replace('æ','ae').replace('ð','d').replace('þ','th')
    s=unicodedata.normalize('NFKD',s);s=''.join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r'\s+',' ',re.sub(r"[^a-z ]+",' ',s.replace("'",'').replace('’',''))).strip()
key=lambda s:' '.join(sorted(norm(s).split()))
def nice(n): return ' '.join('-'.join((p.capitalize() if p.isupper() and len(p)>1 else p) for p in w.split('-')) for w in n.split())
PD={'Goalkeeper':'GK','Centre-Back':'CB','Left-Back':'LB','Right-Back':'RB','Defensive Midfield':'DM','Central Midfield':'CM','Attacking Midfield':'AM','Left Winger':'LW','Right Winger':'RW','Centre-Forward':'ST','Second Striker':'ST','Left Midfield':'LW','Right Midfield':'RW','Sweeper':'CB'}
LN={'GK':'GK','RB':'DF','CB':'DF','LB':'DF','DM':'MF','CM':'MF','AM':'MF','RW':'FW','LW':'FW','ST':'FW'};OKL={'GK':['GK'],'DF':['DF'],'MF':['MF','FW'],'FW':['FW','MF']}
pd=json.load(open(D+'position_detail.json'));P={};idx=collections.defaultdict(set);dob=collections.defaultdict(set)
csv.field_size_limit(10**8)
for r in csv.DictReader(open(D+'people.csv')):
    if r['type']!='player':continue
    q=PD.get(r['position_detail'] or pd.get(r['reep_id'],''))
    if not q:continue
    y=r['date_of_birth'][:4]
    if y and int(y)<1982:continue
    P[r['reep_id']]=(q,r['date_of_birth'],r['name'])
    for n in(r['name'],r['full_name']):
        if n:idx[key(n)].add(r['reep_id'])
    if r['date_of_birth']:dob[r['date_of_birth']].add(r['reep_id'])
for r in csv.DictReader(open(D+'names.csv')):
    if r['reep_id'] in P and len(r['alias'].split())>1 and '.' not in r['alias']:idx[key(r['alias'])].add(r['reep_id'])
tok=collections.defaultdict(set)
for i,(q,d,n) in P.items():
    for t in norm(n).split():
        if len(t)>2:tok[t].add(i)
def find(name,gk,birth=None,line=None):
    if birth:
        T=set(norm(name).split());c=[i for i in dob[birth] if T&set(norm(P[i][2]).split())]
        if not c and len(dob[birth])<200:
            c=[i for i in dob[birth] if any(a[:4]==b[:4] for a in T for b in norm(P[i][2]).split() if len(a)>3 and len(b)>3)]
        if c:
            q=collections.Counter(P[i][0] for i in c if not line or LN[P[i][0]] in OKL[line]).most_common(1)
            if q:return q[0][0]
        return {'GK':'GK','DF':'CB','MF':'CM','FW':'ST'}[line] if line else None
    c=set(idx.get(key(name),()))
    if not c:
        T=[t for t in norm(name).split() if len(t)>2]
        if len(T)>=2:
            s=[tok[t] for t in T if t in tok]
            if len(s)>=2:
                cnt=collections.Counter(i for x in s for i in x);c={i for i,n in cnt.items() if n>=2}
        elif T:c=set(tok.get(T[0],())) if len(tok.get(T[0],()))<=2 else set()
    c=[i for i in c if (P[i][0]=='GK')==gk]
    q=collections.Counter(P[i][0] for i in c)
    if not q:return 'GK' if gk else None
    a=q.most_common(2)
    return a[0][0] if len(a)==1 or a[0][1]>a[1][1] else None
mn=lambda s:min(120,int(str(s).split('+')[0] or 0))
def formation(ps):
    c=collections.Counter(ps)
    if None in c or c['GK']!=1:return ''
    if c['CB']>=3:return '5-4-1' if c['ST']<2 and c['LW']+c['RW']>=2 else '3-5-2'
    if c['ST']>=2:return '4-4-2'
    if c['AM']>=1 and c['DM']+c['CM']<=2:return '4-2-3-1'
    return '4-3-3'
ALIAS={"Côte d'Ivoire":'Ivory Coast','Cabo Verde':'Cape Verde','Congo DR':'DR Congo'}
MAN=dict(x.rsplit(' ',1) for x in '''Fabian Schaer CB,Aaron Ramsdale GK,Callum Wilson ST,Iyenoma Udogie LB,Joshua Cullen DM,Tote Gomes CB,Andre DM,Hwang Heechan LW,Ladislav Krejci CB,Nico Gonzalez DM,Bernardo Silva CM,Rodri DM,Reece James RB,Igor Jesus ST,Yehor Yarmoliuk CM,Beto ST,Kim Minjae CB,Maarten Vandevoordt GK,Marco Gruell LW,Karim Coulibaly CB,Andras Schaefer CM,Jeong Wooyeong LW,Maximilian Mittelstaedt LB,Chris Fuehrich LW,Arthur RB,Jonas Hofmann AM,Janis Blaswich GK,Grischa Proemel CM,Christian Guenter LB,Phillip Mwene LB,Lee Jaesung AM,Kevin Stoeger AM,Luis Diaz LW,Musa Al-Taamari RW,Andres Andrade CB,Otari Kiteishvili AM,Alessandro Schoepf CM,Lee Taeseok LB'''.split(','))
MAN={key(a):b for a,b in MAN.items()}
import difflib
def build(pid,path,ar,squads=None,extra=None,alias={}):
    d=json.load(open(path));teams={};stat=[0,0];ms=[]
    sq={}
    if squads:
        for t in json.load(open(squads)):sq[t['name']]=t['players']
    def team(n):
        n=ALIAS.get(n,n)
        if n not in teams:teams[n]={'id':len(teams)+1,'en':n,'ar':ar.get(n,n),'p':{},'k':{}}
        return teams[n]
    def pl(t,n,gk=False):
        k=key(n)
        if k not in t['k']:
            m=None
            if t['en'] in sq:
                T=set(norm(n).split());b=sorted(((len(T&set(norm(x['name']).split())),x['name']) for x in sq[t['en']]),reverse=True)
                if b[0][0] and (len(b)<2 or b[0][0]>b[1][0]):m=next(x for x in sq[t['en']] if x['name']==b[0][1])
                if not m:
                    f=lambda z:''.join(sorted(norm(z).replace('-',' ').split()));J=lambda z:norm(z).replace(' ','')
                    c=sorted(((difflib.SequenceMatcher(None,J(n),J(x['name'])).ratio(),x['name']) for x in sq[t['en']] if not any(v.get('sq')==x['name'] for v in t['p'].values())),reverse=True)
                    if c and c[0][0]>.68 and (len(c)<2 or c[0][0]-c[1][0]>.04):m=next(x for x in sq[t['en']] if x['name']==c[0][1])
                if m and any(v.get('sq')==m['name'] for v in t['p'].values()):m=None
            i=f"{pid}{t['id']}x{len(t['p'])}"
            q=MAN.get(key(m['name'])) or find(n,gk,m['date_of_birth'],m['pos']) if m else MAN.get(key(n)) or find(n,gk)
            stat[0 if q else 1]+=1
            t['p'][i]={'n':m['name'] if m else nice(n),'no':m['number'] if m else '','q':q,'min':0,'pm':0,'st':0};
            if m:t['p'][i]['sq']=m['name']
            t['k'][k]=i
        return t['k'][k]
    for x in d['matches']:
        if 'lineup' not in x:continue
        T=[team(x['team1']),team(x['team2'])];ft=x['score'].get('et') or x['score']['ft'];full=120 if 'et' in x['score'] else 90
        L=[];G=[];on=[{},{}]
        for s in(0,1):
            l=x['lineup'][s];st=[pl(T[s],p['name'],i==0) for i,p in enumerate(l['starter'])];u=[]
            for i in st:on[s][i]=[0,full]
            for z in sorted(l.get('subs',[]),key=lambda z:mn(z['minute'])):
                a,b=pl(T[s],z['on']),pl(T[s],z['off']);m=mn(z['minute']);u.append([a,b,m])
                if b in on[s]:on[s][b][1]=max(1,m)
                on[s][a]=[m,full]
            bk=[]
            for z in(x.get('bookings') or [[],[]])[s]:
                k=T[s]['k'].get(key(z['name']))
                if k:bk.append([k,'R' if z['type']!='Y' else 'Y',mn(z['minute'])])
                if k and z['type']!='Y' and k in on[s]:on[s][k][1]=max(1,mn(z['minute']))
            L.append({'s':st,'u':u,'b':bk})
        for s in(0,1):
            for g in x.get('goals'+str(s+1)) or []:
                og=bool(g.get('owngoal'));sc=1-s if og else s;k=T[sc]['k'].get(key(g['name']));m=mn(g['minute'])
                G.append([s,k,m,1 if og else 0])
                for z in(0,1):
                    for i,(a,b) in on[z].items():
                        if a<m<=b or (a==0 and m==0):T[z]['p'][i]['pm']+=1 if z==s else -1
        for s in(0,1):
            for i,(a,b) in on[s].items():T[s]['p'][i]['min']+=max(0,b-a)
        ms.append({'d':x['date'],'h':T[0]['id'],'a':T[1]['id'],'s':ft,'et':int(full==120),'g':G,'L':L})
    for t in teams.values():
        games=[m for m in ms if t['id'] in(m['h'],m['a'])];n=len(games);tot=90*n
        gd=sum((m['s'][0]-m['s'][1])*(1 if m['h']==t['id'] else -1) for m in games)/max(n,1)
        for p in t['p'].values():
            q90=p['min']/90;sh=min(1,p['min']/tot) if tot else 0;rel=(p['pm']/q90-gd)*q90/(q90+6) if q90 else 0
            p['b']=round(max(4.5,min(8.2,5.4+2.0*sh**.7+.45*rel+.15*max(-2,min(2,gd)))),1)
        for s in sq.get(t['en'],[]):
            if not any(p.get('sq')==s['name'] for p in t['p'].values()):
                t['p'][f"{pid}{t['id']}s{s['number']}"]={'n':s['name'],'no':s['number'],'q':find(s['name'],s['pos']=='GK',s['date_of_birth'],s['pos']),'b':5.4,'min':0}
    pos={i:p['q'] for t in teams.values() for i,p in t['p'].items()}
    for m in ms:
        for l in m['L']:l['f']=formation([pos[i] for i in l['s']])
    for m in ms:m['d']=m['d']
    note=''
    if extra:
        e=json.load(open(extra));un=set()
        def res(n):
            n=alias.get(n,n)
            if n in teams:return teams[n]['id']
            c=[t for t in teams if set(norm(n).replace(' fc','').split())&set(norm(t).split())-{'fc','united','city','sv','borussia','union','bayer','sport','club','vfl','vfb','tsg','bayern','eintracht'}]
            if len(c)==1:return teams[c[0]]['id']
            un.add(n);t=team(n);t['x']=1;return t['id']
        for x in e['matches']:
            s=x.get('score');s=s.get('ft') if isinstance(s,dict) else s;m={'d':x['date'],'h':res(x['team1']),'a':res(x['team2'])}
            if s:m['s']=s
            ms.append(m)
        note=max(x['date'] for x in e['matches'] if x.get('score'));print('  new names',un)
    ms.sort(key=lambda m:m['d'])
    for i,m in enumerate(ms):m['i']=f'{pid}{i}'
    out={'teams':[{'id':t['id'],'en':t['en'].replace(' FC','').replace(' AFC',''),'ar':t['ar'],**({'x':1} if t.get('x') else {}),'p':[[i,p['n'],p['no'],p['q'] or '',p['b'],p['min']] for i,p in t['p'].items()]} for t in teams.values()],'m':ms}
    os.makedirs('app/packs',exist_ok=True);json.dump(out,open(f'app/packs/{pid}.json','w'),ensure_ascii=False,separators=(',',':'))
    fc=collections.Counter(l['f'] for m in ms if 'L' in m for l in m['L']);un=[p['n'] for t in teams.values() for p in t['p'].values() if not p['q'] and p['min']>900]
    print(pid,len(teams),len(ms),'pos ok/miss',stat,fc,os.path.getsize(f'app/packs/{pid}.json')//1024,'KB; missing regulars',len(un),un[:60]);print('  untranslated',[t['en'] for t in teams.values() if t['ar']==t['en'] and not t.get('x')])
    return teams
EPL=dict(zip(['Liverpool','Bournemouth','Arsenal','Manchester City','Manchester United','Chelsea','Tottenham Hotspur','Newcastle United','Aston Villa','Brighton & Hove Albion','Brentford','Fulham','Everton','Crystal Palace','Wolverhampton Wanderers','West Ham United','Nottingham Forest','Leeds United','Burnley','Sunderland'],'ليفربول,بورنموث,أرسنال,مانشستر سيتي,مانشستر يونايتد,تشيلسي,توتنهام,نيوكاسل,أستون فيلا,برايتون,برينتفورد,فولهام,إيفرتون,كريستال بالاس,وولفرهامبتون,وست هام,نوتنغهام فورست,ليدز يونايتد,بيرنلي,سندرلاند'.split(',')))
XA={'Manchester United FC':'Manchester United','Sunderland AFC':'Sunderland','Manchester City FC':'Manchester City','AFC Bournemouth':'Bournemouth','Chelsea FC':'Chelsea FC','Borussia Mönchengladbach':"Borussia M'gladbach"}
EPL['Chelsea FC']='تشيلسي';EPL.update({'Coventry City FC':'كوفنتري سيتي','Hull City AFC':'هال سيتي','Ipswich Town FC':'إبسويتش تاون'})
AT=dict(zip(['LASK Linz','Sturm Graz','WSG Tirol','TSV Hartberg','Wolfsberger AC','SCR Altach','SV Ried','FC Salzburg','Grazer AK','Austria Wien','Rapid Wien','Blau-Weiß Linz'],'لاسك لينتس,شتورم غراتس,تيرول,هارتبرغ,فولفسبيرغر,ألتاخ,ريد,سالزبورغ,غراتسر,أوستريا فيينا,رابيد فيينا,بلاو فايس لينتس'.split(',')))
BL={'RB Leipzig':'لايبزيغ','Wolfsburg':'فولفسبورغ','Werder Bremen':'فيردر بريمن','VfB Stuttgart':'شتوتغارت','TSG 1899 Hoffenheim':'هوفنهايم','FC Augsburg':'أوغسبورغ','Borussia Dortmund':'بوروسيا دورتموند','1. FC Köln':'كولن','Hamburger SV':'هامبورغ','SV 07 Elversberg':'إلفيرسبرغ','FC Schalke 04':'شالكه','FC Bayern München':'بايرن ميونخ','Heidenheim':'هايدنهايم','Eintracht Frankfurt':'آينتراخت فرانكفورت','Union Berlin':'يونيون برلين','Bayer Leverkusen':'باير ليفركوزن','SC Freiburg':'فرايبورغ','St. Pauli':'سانت باولي','1. FSV Mainz 05':'ماينز',"Borussia M'gladbach":'بوروسيا مونشنغلادباخ'}
NAT={'Czech Republic':'التشيك','Mexico':'المكسيك','South Africa':'جنوب أفريقيا','South Korea':'كوريا الجنوبية','Bosnia and Herzegovina':'البوسنة والهرسك','Bosnia & Herzegovina':'البوسنة والهرسك','Canada':'كندا','Qatar':'قطر','Switzerland':'سويسرا','Brazil':'البرازيل','Haiti':'هايتي','Morocco':'المغرب','Scotland':'اسكتلندا','Australia':'أستراليا','Paraguay':'باراغواي','Turkey':'تركيا','United States':'الولايات المتحدة','USA':'الولايات المتحدة','Curaçao':'كوراساو','Ecuador':'الإكوادور','Germany':'ألمانيا','Ivory Coast':'ساحل العاج','Japan':'اليابان','Netherlands':'هولندا','Sweden':'السويد','Tunisia':'تونس','Belgium':'بلجيكا','Egypt':'مصر','Iran':'إيران','New Zealand':'نيوزيلندا','Cape Verde':'الرأس الأخضر','Saudi Arabia':'السعودية','Spain':'إسبانيا','Uruguay':'الأوروغواي','France':'فرنسا','Iraq':'العراق','Norway':'النرويج','Senegal':'السنغال','Algeria':'الجزائر','Argentina':'الأرجنتين','Austria':'النمسا','Jordan':'الأردن','Colombia':'كولومبيا','DR Congo':'الكونغو الديمقراطية','Portugal':'البرتغال','Uzbekistan':'أوزبكستان','Croatia':'كرواتيا','England':'إنجلترا','Ghana':'غانا','Panama':'بنما'}
if __name__=='__main__':
    ALL={**BL}
    w=build('wc',WC+'worldcup-full.json',NAT,WC+'worldcup.squads.json')
    build('en',FB+'2025-26/en.1-full.json',EPL,None,FB+'2026-27/en.1.json',XA)
    build('de',FB+'2025-26/de.1-full.json',ALL,None,FB+'2026-27/de.1.json',XA)
    build('at',FB+'2025-26/at.1-full.json',AT)
    j=w['Jordan']['p'];print([(p['n'],p['no'],p['q'],p['b'],p['min']) for p in j.values()])
