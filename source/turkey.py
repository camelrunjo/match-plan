# The Turkish league: app/packs/tr.json from public Wikipedia pages (CC BY-SA 4.0), read by fanpulse/tools/turkey.mjs in Saudi-N (branch plan-data).
# Squads: each club's page. Results: the results table of the league page; dates: the clubs' own season pages, and for the rest the round, worked out from
# the weekly win/draw/loss rows. Levels: a first estimate from league appearances (and goals) in each player's infobox. No line-ups: none are published there.
# Clubs keep the numbers and names FanPulse365 uses for them (public/squads/euro.json), since its season data is stored under them.
import json,re,sys,datetime
from wiki import *
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '../../data/tr/raw.json'))
T=[x.split('|') for x in '''GAL|Galatasaray|غلطة سراي|Galatasaray S.K. (football)
FEN|Fenerbahçe|فنربخشة|Fenerbahçe S.K. (football)
BEŞ|Beşiktaş|بشكتاش|Beşiktaş J.K.
TRA|Trabzonspor|طرابزون سبور|Trabzonspor
BAŞ|Başakşehir|باشاك شهير|İstanbul Başakşehir F.K.
SAM|Samsunspor|سامسون سبور|Samsunspor
GÖZ|Göztepe|غوزتيبي|Göztepe S.K.
KON|Konyaspor|قونيا سبور|Konyaspor
RİZ|Rizespor|ريزا سبور|Çaykur Rizespor
ALA|Alanyaspor|ألانيا سبور|Alanyaspor
GAZ|Gaziantep|غازي عنتاب|Gaziantep F.K.
KAS|Kasımpaşa|قاسم باشا|Kasımpaşa S.K.
KOC|Kocaelispor|كوجالي سبور|Kocaelispor
GEN|Gençlerbirliği|غنتشلر بيرليغي|Gençlerbirliği S.K.
EYÜ|Eyüpspor|أيوب سبور|Eyüpspor
ERZ|Erzurumspor|أرضروم سبور|Erzurumspor F.K.
AME|Amed|آمد سبور|Amed S.F.K.
ÇOR|Çorum|تشوروم|Çorum F.K.'''.split('\n')]
ID={t[0]:i+1 for i,t in enumerate(T)};KEY={'alanya':'ALA','amed':'AME','akşehir':'BAŞ','beşiktaş':'BEŞ','çorum':'ÇOR','erzurum':'ERZ','eyüp':'EYÜ','fenerbahçe':'FEN','galatasaray':'GAL','gaziantep':'GAZ','gençlerbirliği':'GEN','göztepe':'GÖZ','kasımpaşa':'KAS','kocaeli':'KOC','konya':'KON','rize':'RİZ','samsun':'SAM','trabzon':'TRA'}
def who(s):
    s=s.lower().replace('i̇','i');c={v for k,v in KEY.items() if k in s};return c.pop() if len(c)==1 else None
# --- results and dates
LG=D['season']['2026–27 Süper Lig'];UP=LG['at'][:10];R={}
for h,a,s in re.findall(r'\|\s*match_(\w{3})_(\w{3})\s*=([^\n|]*)',LG['x']):
    m=re.search(r'(\d+)\s*[–−-]\s*(\d+)',re.sub(r'<!--.*?-->','',s))
    if m:R[h,a]=[int(m[1]),int(m[2])]
# Checked by hand against Turkish match reports, 1 January 2027: one cell of the results table was in the wrong row, and four were still empty
if UP<'2027-01-15':
    R.pop(('BAŞ','EYÜ'),None);R.update({('BAŞ','ERZ'):[1,1],('ÇOR','RİZ'):[2,1],('ÇOR','AME'):[0,4],('GEN','ÇOR'):[2,1],('SAM','GAZ'):[1,1]})
FIX={('ÇOR','AME'):'2026-12-11',('GEN','ÇOR'):'2026-12-20',('SAM','GAZ'):'2026-12-20'}
W={};RD={}
for k,v in D['season'].items():
    me=who(k)
    if not me or 'women' in k or 'Süper Lig' in k:continue
    for b in tpl(v['x'],'football ?box(?: collapsible)?'):
        f=fields(b);h,a=who(plain(f.get('team1'))),who(plain(f.get('team2')));r=re.match(r'\D*(\d+)',f.get('round','')) ;d=date(f.get('date'))
        if not h or not a or not r or not d or d<'2026-08-10' or me not in(h,a) or re.search('final|cup|group|leg',f.get('round',''),re.I):continue
        r=int(r[1])
        if (h,a) in RD and RD[h,a]!=r:print('  round differs',h,a,RD[h,a],r,k);continue
        RD[h,a]=r
        if (h,a) in W and W[h,a]!=d:print('  date differs',h,a,W[h,a],d,k)
        W[h,a]=max(d,W.get((h,a),''))
        s=re.search(r'(\d+)\s*[–−-]\s*(\d+)',plain(f.get('score')))
        if s:
            s=[int(s[1]),int(s[2])]
            if R.get((h,a)) and R[h,a]!=s:print('  score differs',h,a,R[h,a],s,k)
            R.setdefault((h,a),s)
W={**FIX,**W}
print('results',len(R),'with a date',sum(k in W for k in R),'scheduled',len(W))
# The clubs without a season page: which round each of their matches was in, from "home/away, won/drawn/lost" of every club in every round (tr.wikipedia)
TK=dict(BJK='BEŞ',ÇYR='RİZ',ÇFK='ÇOR',EFK='ERZ',FNB='FEN',GFK='GAZ',İBF='BAŞ');WK={}
for k,v in re.findall(r'res_(\w+)\s*=([^\n]*)',D['trseason']['2026-27 Süper Lig']['x']):WK[TK.get(k,k)]=[x.strip() for x in v.split('/')]
N=max(sum(bool(x) for x in v) for v in WK.values());sg=lambda s:'GBY'[0 if s[0]>s[1] else 1 if s[0]==s[1] else 2]
fits=lambda h,a,r:WK[h][r-1][:1]=='E' and WK[a][r-1][:1]=='D' and WK[h][r-1][1:]=={'G':'Y','B':'B','Y':'G'}.get(WK[a][r-1][1:]) and ((h,a) not in R or sg(R[h,a])==WK[h][r-1][1:])
bad=[(k,r) for k,r in RD.items() if r<=N and k in R and not fits(*k,r)];print('rounds that disagree with the weekly rows',bad)
for k,_ in bad:del RD[k]
slots={};seen=set()
cand={(r,h):[a for a in ID if a!=h and fits(h,a,r)] for r in range(1,N+1) for h in ID if WK[h][r-1][:1]=='E'}
for (h,a),r in RD.items():
    if r<=N and (r,h) in cand and a in cand[r,h]:cand[r,h]=[a]
def prune(c):
    go=True
    while go:
        go=False
        for (r,h),l in c.items():
            if not l:return False
            if len(l)==1:
                for k in c:
                    if k!=(r,h) and l[0] in c[k] and (k[0]==r or k[1]==h):c[k]=[x for x in c[k] if x!=l[0]];go=True
        # every known result is played exactly once
        for h,a in R:
            w=[r for r in range(1,N+1) if a in c.get((r,h),())]
            if not w:return False
            if len(w)==1 and len(c[w[0],h])>1:c[w[0],h]=[a];go=True
    return True
def solve(c,out,lim=400):
    if len(out)>=lim or not prune(c):return
    o=[k for k in c if len(c[k])>1]
    if not o:out.append({(h,l[0]):r for (r,h),l in c.items()});return
    k=min(o,key=lambda k:len(c[k]))
    for a in c[k]:solve({**{x:list(y) for x,y in c.items()},k:[a]},out,lim)
S=[];solve({k:list(v) for k,v in cand.items()},S);print('ways to fit the rounds',len(S))
if not S:raise SystemExit('the weekly rows and the results do not fit')
SURE={k:r for k,r in S[0].items() if all(x.get(k)==r for x in S)};print('sure rounds',len(SURE),'of',N*9,'| results without one',[k for k in R if k not in SURE],'| played, score unknown',[k for k in SURE if k not in R])
DAY={}
for k,r in {**SURE,**{k:r for k,r in RD.items() if r>N}}.items():
    if k in W:DAY.setdefault(r,[]).append(W[k])
DAY={r:sorted(l)[len(l)//2] for r,l in DAY.items()};print('round dates',dict(sorted(DAY.items())))

# --- squads
START=datetime.date(2026,8,14);PLAYED=sorted(datetime.date.fromisoformat(W.get(k) or DAY[r]) for k,r in SURE.items())
teams=[];seen={}
PT={k:0 for k in ID};GD=dict(PT);PLD=dict(PT)
for (h,a),s in R.items():
    PLD[h]+=1;PLD[a]+=1;GD[h]+=s[0]-s[1];GD[a]-=s[0]-s[1];PT[h]+=3*(s[0]>s[1])+(s[0]==s[1]);PT[a]+=3*(s[0]<s[1])+(s[0]==s[1])
print('table',', '.join(f'{k} {PT[k]} ({PLD[k]})' for k in sorted(ID,key=lambda k:-PT[k])))
for c,en,ar,pg in T:
    x=D['clubs'][pg]['x'] if c!='FEN' else D['season']['2026–27 Fenerbahçe S.K. season']['x'];i=re.search(r'\n==+\s*(?:Current squad|First[- ]team(?: squad)?|Squad|Players\s*=|Current players)',x,re.I);x=x[i.start():] if i else x
    j=re.search(r"\n(?:=+\s*[^=\n]*(?:loan|reserve|youth|academy|former|notable|retired|other)|'{3}[^\n]*loan)",x[5:],re.I);x=x[:j.start()+5] if j else x
    i=re.search(r'(?:updated|as of)[^\n]{0,80}',x,re.I);P=[];up=date(i[0]) if i else ''
    for b in tpl(x,'fs ?player|football squad player|fs2 player|fb si player'):
        f=fields(b);n=f.get('name') or f.get('p','');q=(f.get('pos') or '').upper()
        m=re.search(r'\[\[([^\]|]+)',n);s=re.search(r'sortname\s*\|([^|}]+)\|([^|}]+)',n,re.I);lk=m[1].strip() if m else (s[1]+' '+s[2]).strip() if s else '';nm=(s[1]+' '+s[2]).strip() if s else plain(n)
        q=next((z for z in('GK','DF','MF','FW') if z in q),'')
        if len(nm)<3 or not q:continue
        full=re.sub(r'\s*\(.*?\)','',lk);nm=full if full and len(nm.split())==1 and len(full.split())>1 and nm.split()[0] in full else nm
        nm={'Yiğit Efe Demir': 'Yiğit Demir', 'Jayden Oosterwolde (*)': 'Jayden Oosterwolde', 'İrfan Can Kahveci': 'İrfan Kahveci', 'Amara Diouf (*)': 'Amara Diouf', 'Franculino Djú': 'Franculino'}.get(nm,nm)   # as FanPulse365 writes them
        b=next(tpl((D['players'].get(lk) or {}).get('x',''),r'infobox football biography[^|\n}]*'),None);I=fields(b) if b else {}
        bd=re.search(r'(\d{4})\|(\d+)\|(\d+)',I.get('birth_date') or I.get('birthdate') or f.get('age') or '');bd=f'{bd[1]}-{int(bd[2]):02}-{int(bd[3]):02}' if bd else None
        w=places(plain(I.get('position')),q) or places(intro((D['players'].get(lk) or {}).get('x','')),q)
        if not w:
            z=find(nm,q=='GK',bd,q) if bd and lk else find(nm,q=='GK') if len(nm.split())>1 else None
            if z and z in WIDE[q] and not(bd and lk and z==LN[q]):w=[z]
        r,g,cp,here,gone=level(I,lambda x:who(x)==c,lambda u:min(N,sum(d<=u for d in PLAYED)//9)) if I else (None,0,0,True,False)
        if gone:print('  has left',nm,c,plain(I.get('club_update') or I.get('club-update')));continue
        v=worth(r,g,q,cp,GD[c]/PLD[c])
        P.append(dict(id='w'+b36('tr'+nm),n=nm,no=num(f.get('no') or f.get('n')) or '',q=(w or [LN[q]])[0],alt=(w or [])[1:],un=0 if w else 1,b=v,r=r,here=here,box=bool(b)))
    for p in P:
        if p['id'] in seen:print('  twice',p['n'],seen[p['id']],c)
        seen[p['id']]=c
    if len(P)<18:print('FEW',c,len(P))
    miss=[p['n'] for p in P if p['box'] and not p['here']]
    print(c,len(P),'squad dated',up,'| keepers',sum(p['q']=='GK' for p in P),'| exact',sum(not p['un'] for p in P),'| level known',sum(p['r'] is not None for p in P),'| page says another club',miss)
    teams.append(dict(id=ID[c],en=en,ar=ar,p=[[p['id'],p['n'],p['no'],p['q'],p['b'],0,'',p['alt'],p['un']] for p in P],s='en:'+pg,d=up))
# What is left: round 17 pairs those who have not met; each match comes back 17 rounds later with the sides changed. Checked against the clubs' own schedules
if UP<'2027-01-15':   # round 17 as the Turkish federation announced it on 29 December 2026
    for h,a,d in(('GAZ','GAL',15),('ÇOR','KON',16),('FEN','AME',16),('RİZ','GEN',17),('ERZ','TRA',17),('EYÜ','SAM',17),('GÖZ','BEŞ',17),('KOC','KAS',18),('ALA','BAŞ',18)):
        assert RD.get((a,h))!=17,(h,a);RD[h,a]=17;W[h,a]=f'2027-01-{d}'
RND={**RD,**SURE};met={frozenset(k) for k in SURE};left=[(x,y) for x in ID for y in ID if x<y and frozenset((x,y)) not in met];r17=[k for k,r in RD.items() if r==17]
print('round 17:',len(left),'pairs left, sides known for',len(r17),'| others',[p for p in left if p not in r17 and p[::-1] not in r17])
turn=[(k,r) for k,r in RND.items() if r>17];assert not [1 for k,r in turn if k[::-1] in RND and RND[k[::-1]]!=r-17],[(k,r,RND[k[::-1]]) for k,r in turn if k[::-1] in RND and RND[k[::-1]]!=r-17]
NEXT={k:17 for k in r17};NEXT.update({k[::-1]:r+17 for k,r in RND.items() if r<=17})
ms=[dict(d=W.get(k) or DAY[r],h=ID[k[0]],a=ID[k[1]],s=R[k]) for k,r in SURE.items()]+[dict(d=W.get(k) or DAY[r],h=ID[k[0]],a=ID[k[1]]) for k,r in NEXT.items()]
ms.sort(key=lambda m:m['d']);[m.update(i=f'tr{i}') for i,m in enumerate(ms)]
out=dict(teams=[{k:v for k,v in t.items() if k not in('s','d')} for t in teams],m=ms,squads=UP);json.dump(out,open('app/packs/tr.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump([dict(id=t['id'],en=t['en'],ar=t['ar'],s=t['s'],d=t['d'],p=t['p']) for t in teams],open('../../data/tr/euro-tr.json','w'),ensure_ascii=False)
print(len(teams),'clubs',sum(len(t['p']) for t in teams),'players',len(ms),'matches,',sum('s' in m for m in ms),'played')
if '-v' in sys.argv:
    for c in('TRA','GAL','AME'):print(c,sorted([(p[4],p[1],p[3]) for p in teams[ID[c]-1]['p']],reverse=True)[:16])
