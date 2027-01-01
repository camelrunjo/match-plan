# Spain, Italy and France: app/packs/{es,it,l1}.json. Squads as in FanPulse365 (public/squads/euro.json, from Wikipedia, CC BY-SA 4.0); levels from the players' infoboxes
# (data/eu/raw.json, read by tools/levels.mjs on the plan-data branch); last season's results and this season's schedule from openfootball (CC0). No line-ups.
import json,re,sys,datetime,collections
from wiki import *
from pack import norm
E=json.load(open('../../saudi-n/fanpulse/public/squads/euro.json'));D=json.load(open('../../data/eu/raw.json'));FB='../../data/football.json/'
NM={'Atlético Madrid':'Club Atlético de Madrid','Athletic Bilbao':'Athletic Club','Inter':'FC Internazionale Milano','Brest':'Stade Brestois 29','Lyon':'Olympique Lyonnais','Rennes':'Stade Rennais FC 1901'}
BOX={'Inter':'Inter Milan','Roma':'Roma','Marseille':'Marseille'}
tk=lambda s:{x for x in norm(s).split() if x not in('fc','cf','ac','as','rc','ud','cd','ca','us','ssc','ss','de','calcio','club','cfc','bc','ogc','losc','aj','hac','sco','rcd','stade','olympique','sc','afc','football','es','estac')}
score=lambda x:x.get('score') if isinstance(x.get('score'),list) else (x.get('score') or {}).get('ft')
out={};show='-v' in sys.argv
for lg,of,G in(('es','es.1',38),('it','it.1',38),('l1','fr.1',34)):
    L=E['t'][lg];S={s:json.load(open(FB+f'{s}/{of}.json'))['matches'] for s in('2025-26','2026-27')};names={x[k] for s in S.values() for x in s for k in('team1','team2')};now={x['team1'] for x in S['2026-27']};id_={}
    for t in L:
        w=[NM[t['en']]] if t['en'] in NM else [n for n in now if tk(t['en'])<=tk(n)]
        if len(w)>1:w=[n for n in w if tk(t['en'])==tk(n)] or w
        assert len(w)==1 and w[0] in now,(lg,t['en'],w,sorted(now));assert w[0] not in id_,w;id_[w[0]]=t['id']
    assert len(id_)==len(now)==len(L),(lg,now-set(id_))
    down=sorted(names-set(id_));AR={'Girona FC':'جيرونا','RCD Mallorca':'مايوركا','Real Oviedo':'ريال أوفييدو','Hellas Verona FC':'هيلاس فيرونا','US Cremonese':'كريمونيزي','AC Pisa 1909':'بيزا','FC Nantes':'نانت','FC Metz':'ميتز'}
    down={n:900+i for i,n in enumerate(down)};ids={**id_,**down};print(lg,'went down',down)
    ms=[]
    for s,l in S.items():
        for x in l:
            r=score(x)
            if not r and (s=='2025-26' or x['date']<E['up']):continue     # played, but the open schedule has no score yet
            ms.append(dict(i=f'{lg}{len(ms)}',d=x['date'],h=ids[x['team1']],a=ids[x['team2']],**({'s':r} if r else {})))
    gd=collections.Counter();n=collections.Counter()
    for m in ms:
        if 's' in m:n.update([m['h'],m['a']]);gd[m['h']]+=m['s'][0]-m['s'][1];gd[m['a']]-=m['s'][0]-m['s'][1]
    days=sorted(x['date'] for x in S['2026-27']);played=lambda u:min(G,sum(d<=str(u) for d in days)*2//len(L));start=datetime.date.fromisoformat(days[0]);teams=[]
    for t in L:
        x=D['clubs'][t['s'][3:]]['x'];lk={};me=tk(BOX.get(t['en'],t['en']));mine=lambda c:not RES.search(c.strip()) and bool(tk(c)) and (tk(c)<=me or me<=tk(c))
        for b in tpl(x,'fs ?player|football squad player|fs2 player|fb si player'):
            f=fields(b);q=f.get('name') or f.get('p','');m=re.search(r'\[\[([^\]|]+)(?:\|([^\]]*))?',q);s=re.search(r'sortname\s*\|([^|}]+)\|([^|}]+)',q,re.I);l=m[1].strip() if m else f'{s[1].strip()} {s[2].strip()}' if s else ''
            for z in(l,re.sub(r'\s*\(.*?\)','',l),plain(q),m and m[2]):
                if z:lk[norm(z)]=(l,(f.get('pos') or '').upper())
        P=[];gone=[];else_=[];know=0;bad=[]
        for p in t['p']:
            l,q=lk.get(norm(p[1]),('',''));q=next((z for z in('GK','DF','MF','FW') if z in q),{'GK':'GK','CB':'DF','LB':'DF','RB':'DF','DM':'MF','CM':'MF','AM':'MF'}.get(p[3],'FW'));pg=D['players'].get(l)
            b=next(tpl(pg['x'],r'infobox football biography[^|\n}]*'),None) if pg else None
            if len(t['p'])>40 and not b:bad.append(p[1]);continue      # a squad list someone filled with invented names: keep players who have a page
            I=fields(b) if b else {};r,g,cp,here,left=level(I,mine,played,G,start) if I else (None,0,0,True,False)
            if left:gone.append(p[1]);continue
            if not here:else_.append((p[1],plain(I.get('currentclub') or I.get('current_club') or ''),plain(I.get('club_update') or I.get('club-update') or '')))
            know+=r is not None;p=[*p];p[4]=worth(r,g,q,cp,gd[t['id']]/max(1,n[t['id']]));P.append(p)
        assert len(P)>=17,(t['en'],len(P));print(' ',t['en'],len(P),'level known',know,'keepers',sum(p[3]=='GK' for p in P),'| left',gone,'| elsewhere',else_,*(['| invented',bad] if bad else []));teams.append(dict(id=t['id'],en=t['en'],ar=t['ar'],p=P))
        if show and t['id']<5:print('    ',[(p[4],p[1],p[3]) for p in sorted(P,key=lambda p:-p[4])[:13]])
    for k,i in down.items():teams.append(dict(id=i,en=re.sub(r'^(RCD|US|AC|FC) | FC$| 1909$','',k),ar=AR[k],p=[],x=1))
    json.dump(dict(teams=teams,m=ms,squads=E['up']),open(f'app/packs/{lg}.json','w'),ensure_ascii=False,separators=(',',':'));print(lg,len(L),'clubs',sum(len(t['p']) for t in teams),'players',sum('s' in m for m in ms),'results',sum('s' not in m for m in ms),'to come')
