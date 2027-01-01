# Reading Wikipedia's wikitext (CC BY-SA 4.0): templates, dates, exact positions, and a first estimate of a player's level from his infobox
import re,datetime
def tpl(s,pat):
    for m in re.finditer(r'\{\{\s*(?:'+pat+r')\s*(?=[|\n}])',s,re.I):
        d=0;i=m.start()
        while i<len(s):
            if s[i:i+2]=='{{':d+=1;i+=2;continue
            if s[i:i+2]=='}}':
                d-=1;i+=2
                if not d:break
                continue
            i+=1
        yield s[m.start()+2:i-2]
def fields(s):
    o=[];d=0;b='';i=0
    while i<len(s):
        t=s[i:i+2]
        if t in('{{','[['):d+=1;b+=t;i+=2;continue
        if t in('}}',']]'):d-=1;b+=t;i+=2;continue
        if s[i]=='|' and not d:o.append(b);b=''
        else:b+=s[i]
        i+=1
    o.append(b);return{k.strip().lower():v.strip() for k,v in(x.split('=',1) for x in o[1:] if '=' in x)}
plain=lambda s:re.sub(r"'''?|<[^>]*>",'',re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',re.sub(r'<!--.*?-->|<ref[^>]*/>|<ref.*?</ref>','',s or '',flags=re.S))).strip()
MON={m:i+1 for i,m in enumerate('January February March April May June July August September October November December'.split())}
def date(s):
    m=re.search(r'(\d{1,2}) (\w+),? (20\d\d)',s or '') or None
    if m and m[2] in MON:return f'{m[3]}-{MON[m[2]]:02}-{int(m[1]):02}'
    m=re.search(r'(\w+) (\d{1,2}),? (20\d\d)',s or '')
    if m and m[1] in MON:return f'{m[3]}-{MON[m[1]]:02}-{int(m[2]):02}'
    m=re.search(r'(20\d\d)\|(\d+)\|(\d+)',s or '');return f'{m[1]}-{int(m[2]):02}-{int(m[3]):02}' if m else ''
def places(w,line):
    o=[];add=lambda*p:[o.append(x) for x in p if x not in o];side='L' if re.search(r'\bleft\b',w,re.I) and not re.search(r'\bright\b',w,re.I) else 'R'
    if line=='GK':return['GK']
    for x in re.split(r'[,/;|•\n*]|\band\b|\bor\b',w.lower()):
        x=x.replace('-',' ').strip()
        if re.search('wing ?back|full ?back',x):add(*(['LB'] if 'left' in x else ['RB'] if 'right' in x else ['RB','LB']))
        elif re.search('left ?back',x):add('LB')
        elif re.search('right ?back',x):add('RB')
        elif re.search('(cent(re|er)|central) ?(back|defender)',x):add('CB')
        elif 'defensive mid' in x:add('DM')
        elif re.search('attacking mid|second striker|playmaker',x):add('AM')
        elif re.search('(cent(re|er)|central) mid',x):add('CM')
        elif re.search('left (mid|wing)',x):add('LW')
        elif re.search('right (mid|wing)',x):add('RW')
        elif re.search('wing|wide mid',x):add(*(['LW','RW'] if side=='L' else ['RW','LW']))
        elif re.search('striker|cent(re|er) forward',x):add('ST')
    ok={'DF':'CB LB RB DM','MF':'DM CM AM LW RW LB RB','FW':'LW RW ST AM'}[line].split();return o[:4] if o and o[0] in ok else None
intro=lambda x:m[1] if (m:=re.search(r"(?:\bplay(?:s|ed|ing)?(?: \w+){0,2} as (?:an? |the )?|\bfootballer and )([^.\n]{3,90})",re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]|'''?",r'\1',x),re.I)) else ''
from pack import find   # CC0 player register, for those without an infobox
WIDE={'GK':['GK'],'DF':['CB','LB','RB','DM'],'MF':['DM','CM','AM','LW','RW'],'FW':['LW','RW','ST','AM']}
LN={'GK':'GK','DF':'CB','MF':'CM','FW':'ST'}
num=lambda s:int(m[0]) if (m:=re.search(r'\d+',plain(s or ''))) else None
RES=re.compile(r"\b(B|C|II|2|U-?\d\d|Castilla|Atl\u00e8tic|Primavera|Next Gen|Futuro|Under-\d\d)$")
def level(f,mine,played,G=34,start=datetime.date(2026,8,14)):
    # mine(club): is it his club now? played(day): league rounds played by then; G: rounds in a season
    # share of the league matches he played, newest spells first; None when the page does not say
    try:u=datetime.date.fromisoformat(date(f.get('club_update') or f.get('club-update') or ''))
    except ValueError:u=datetime.date(2026,7,1)
    now=played(u) if u>=start else 0
    L=[]
    for i in range(1,40):
        y,c=plain(f.get(f'years{i}')),plain(f.get(f'clubs{i}'));k=num(f.get(f'caps{i}'));m=re.match(r'(\d{4})(?:\s*[–-]\s*(\d{4})?)?',y or '')
        if not m or k is None:continue
        a=int(m[1]);op=bool(re.search(r'[–-]\s*$',y.strip()));b=int(m[2]) if m[2] else (2026 if op else a);L.append([a,b,op,k,num(f.get(f'goals{i}')) or 0,c])
    gone=not plain(f.get('currentclub') or f.get('current_club') or f.get('current club') or '') and u>=datetime.date(2026,9,15) and not any(z[2] for z in L)
    av=pl=go=0;here=False
    L.sort(key=lambda z:(z[1],z[2],z[0]))
    for a,b,op,k,g,c in reversed(L):
        if op and mine(c):here=True
        if b<2025 or av>=50:continue
        n=(now if a>=2026 else G*(2026-a)+now) if op else max(17 if a==b else G*(b-a),k)
        if 'loan' not in c.lower():n=max(k if not op or n else 0,n-G*sum(max(.5,y-x) for x,y,_,_,_,z in L if 'loan' in z.lower() and a<=x and y<=b))   # away on loan for part of it
        if op and a>=2026 and k>now:n=k if now else 0
        if n<5:continue
        if RES.search(c):k*=.25;g*=.25   # a reserve side
        w=min(1,40/n);av+=n*w;pl+=min(k,n)*w;go+=g*w
    cp=max([num(f.get(f'nationalcaps{i}') or f.get(f'national_caps{i}')) or 0 for i in range(1,12) if not re.search(r'U-?\d\d|under|youth|olympic',plain(f.get(f'nationalteam{i}') or f.get(f'national_team{i}') or ''),re.I)] or [0])
    return (pl/av if av>=5 else None),(go/pl if pl>=8 else 0),cp,here,gone
def b36(s):
    n=2166136261
    for c in s.encode():n=((n^c)*16777619)&0xffffffff
    o=''
    while n:o='0123456789abcdefghijklmnopqrstuvwxyz'[n%36]+o;n//=36
    return o or '0'
def worth(r,g,q,cp,gd):   # r: share of matches played, g: goals a match, q: line, cp: caps, gd: the club's goal difference a match
    v=5.9 if r is None else 5.3+2.1*min(1,r)**.8
    if q in('FW','MF') and r:v+=min(.8,g*1.3)*min(1,r*1.5)
    return round(max(4.8,min(8.3,v+.35*min(1,cp/40)+.12*max(-2,min(2,gd)))),1)
